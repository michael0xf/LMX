# Native compilation and the route to §§8–8a

**Evidence boundary, 2026-10-02.** This is the historical checkpoint log.
Descriptor-return address probes below do not establish the corrected unary
`@Structure`/`@Array` rule: address the actual reference-holding cell and add
one level, rather than reload the descriptor. Likewise, old bare-reference
rebinding and explicit-dereference-only invocation are superseded by ordinary
reference application and explicit `@:` reassignment. The accepted corrections
were queued after graph repair in [the archived v2 plan](https://gitlab.com/michael0xf/lmx/-/blob/1f500b14a299b1a56ff3ca28fe25c206eaddf34f/next_core_tasks_v2.md#critical-pointer-to-struct-bug).
Preserve the measured results below without reusing them as new acceptance.

Status: 2026-10-01, development checkpoint `6be1235` contains the verified
common-assignment repair. Checkpoint `e7935be` adds whole-Array descriptor
addressing and the shared lexical lookup repair. Checkpoint `c8167af` closes
bounded expression/actual spans and the shared pointer-actual checker.
Checkpoint `5f11b50` adds ordinary whole-Array descriptor values and the
shared declared-element address type. Checkpoint `74df17d` closes the bounded
own-reference reception/path-admission repair. Checkpoint `0c5dd61` removes
re-entry publication suppression and fixes current-occurrence path calls.
Checkpoint `71c4743` lands typed portable reference values and the common
argument/result transport ABI. Checkpoint `e70689c` closes source-site visibility
over existing declaration rows and reached admission-layout provenance.
Checkpoint `621e8af` closes ordinary native-word dispatch and common stop
propagation. Checkpoint `8359a59` lands the bounded ordinary merge-result repair;
general selector/use-edge projection and callable work remain open. Code work
is paused after this checkpoint and the v2 documentation handoff at the author's
request. No next code/build stage is authorized by this record.
Stable is not promoted.
Implementation evidence and remaining work, not a language specification.

<a id="merge-result-value-release"></a>
## Ordinary merge-result projection: checkpoint 8359a59

The corrected frozen source is based on `f980dce`, with 25 explicitly owned paths.
Translator SHA256:
`25BEE8EB02491BD3934BBC923F0C51FE57069AA86E4A2D729B8187085B80048E`;
harness SHA256:
`B74EF589FFE38C3FB79A00A798CAE5C08D5B8F9D78DF6F84ED6D0A7129AC7009`.
The exact 25 owned files were committed as
`8359a59f67b87382c55eb402e9f09f9a4b1ce954` and fast-forwarded into main.
This is a bounded release, not full clean-kernel approval.

The bounded implementation removes the unit-global result slots and the
merge-name binding index. A merge declaration resolves through its ordinary
own row, keyed by source declaration, method and host; operands resolve before
that new binding becomes visible. Existing `mrs/msrc` records describe the
complete composed schema, including added and repeated fields, rather than
another runtime store. A translation-only schema view serves named schemas
and composed result schemas. Value, address and admission consumers use that
view; the first operand's model is not substituted for the complete result.

Native and walker construction store the successful result once in the ordinary
own place. The walker uses an internal SELF leaf for its already existing
executing occurrence: this adds neither a source receiver nor a context graph.
The expression's actual host supplies the parent. Both paths collect actual
operand profiles. If merge retains an existing qualified descriptor, its
identity, parent and genuine layout provenance remain unchanged; a fresh result
gets its own declaration token only after construction succeeds. Failed merge
does not publish a result or replace the receiving reference.

Earlier focused evidence, under `C:/Nyasha_Planet/LMX/build`:

- `l2_harness/merge_value_final_focus_20261001_01`: 38/38 targets. All 16
  live owned files and 14 available staged copies independently match the
  start manifest. Generated relationships confirm ordinary SET destinations
  and PRIM_PUB's actual SELF operand, including the four preserved legacy pins.
- `l2_harness/merge_value_native_{schema,host,failure,repeat,retained}_20261001_01`:
  the five rich fixtures also execute with native helper methods. Each has
  successful native-root and cleared-root runs (13/17 checks, or 19/23 for
  retained). These use the earlier `_14` production binary; their fixture
  bytes matched focus01. The hosted fixture is subsequently corrected as
  described below. These runs do not replace the corrected frozen gates.
  Cleared root alone is not evidence of walked helpers.
- `merge_value_self_20261001_04`: 54/54 checks, including distinct executing
  data versus code occurrence and retained parent/provenance. Final kernel
  acceptance must repeat this on the frozen source.

The first full run, `l2_harness/merge_value_full_20261001_01`, is red:
1056/1108, 52 failures. Exact-ID comparison retains the previous 48 failures;
all eight added rows pass, with no removed or duplicate rows. Four regressions
remain: `unit_t7_from_int`, `unit_walk_self_path_copy`,
`unit_named_self_path_copy`, and `unit_walk_named_self_path_copy`.
The two named-copy rows stop before dispatch because their test-only observer
still hooks the unprofiled constructor, while the emitter now calls the profiled
one. Its successful-result observation must move with that API, preserving all
identity/execution assertions. The walked self-path case has an empty root
operator graph despite successful native execution: the quiet walker-count
pass enters the common own resolver without the current method context.
The old global merge-name lookup had masked this defect. Restore the common
source/method context, not that global lookup. The diagnostic case is also a
production classification error: shape-only merge detection registers
`return: merge(...)` as a result-own declaration named `return`, preempting
the expression's operand check. Repair must use the common outer statement
role, not a special exception for `return`. Further inspection showed the old
T7 "no operands" message also came from that outer-shape route, counting only
leading atoms of the legacy data-first expression. Restoring that text would
not prove correct merge-expression or integer-result admission. These results
are not a new accepted baseline.

The first kernel run, `l2src/merge_value_kernel_20261001_01`, is also red:
280/286. Six selftests fail at link time (`lmx_copy_msg_terminal`,
`lmx_merge_into`, `lmx_merge_override`, `lmx_merge_parts`, `lmx_merge`,
`lmx_multi_profile_merge`, each with `_selftest` suffix). Their embedded arena
code collides with the newly linked implements object's dependency closure.
These six programs have not executed; fixing the closure must not suppress
tests or allow duplicate definitions.

`l2_harness/merge_value_repair_20261001_01` then passes 40/42 targets.
All three self-path regressions recover: the copied-method root again contains
four real EXEC nodes and passes native/root-walk runs (13/17 checks); both
named-copy observers capture the actual profiled result and retain the original
identity and dispatch assertions. The remaining T7 error is an inner receiving-
context limitation, not the original bogus result declaration.
The other red is our new host fixture: its inner destination reuses an already
visible outer `copy`. This is not a new declaration under the current general
head rule. The fixture must use a distinct inner name while retaining parent,
physical-path, address and per-iteration independence checks; the classifier
must not gain a host-specific shadow exception.

`l2src/merge_value_closure_preflight_20261001_01/results.json` independently
records all six corrected dependency closures translating, compiling, linking
and running successfully: 174 total checks, zero failures. This direct-entry
preflight does not replace the next full kernel run.

`l2_harness/merge_value_repair_20261001_02` passes 47/47 targets with the
distinct inner destination and preserved host/copy checks. The old T7 source
now has an explicitly identified implementation-boundary diagnostic, not a
claimed language prohibition or evidence of integer-result admission. A
separate `unit_merge_value_int_return_refused` constructs a real merge result
and tests its rejection by an int result contract; the schema fixture tests
successful reception by a Structure result contract. The frozen final chain
uses those witnesses together.

Final frozen-source evidence (all paths beneath `C:/Nyasha_Planet/LMX/build`):

| Run | Result |
| --- | --- |
| `l2_harness/merge_value_final_focus_20261001_02` | 48/48 |
| Restored final focus, recorded in `end_owned_manifest.json` | 48/48 after mutations |
| `l2_harness/merge_value_full_20261001_02` | 1110 targets; 1062 OK; exact same 48 baseline failures |
| `l2src/merge_value_kernel_20261001_02` | 286/286, including all six corrected link closures |
| `l3_interp/merge_value_final_20261001_02` | 11 suites, 295 checks; four type-budget controls green |

Exact comparison against `uniform_dispatch_full_20261001_02`: ten added rows,
all OK; zero regressions, fixes, removed rows or duplicate IDs. The four
intermediate full01 regressions are closed. This comparison was independently
recomputed; it does not excuse the retained 48 failures or claim stage 8.

The final directory contains `baseline_comparison.json`,
`final_verification.json`, `end_owned_manifest.json`, `commit_verification.json`
and `mutant_verification.json`. All 25 committed blobs equal the gated manifest.
Live source and 91 staged owned copies match; the broader 1218 staged LM2 inputs,
44 L3 sources and four gate-start manifests have no recorded mismatch. Parent
independently rehashed the 25 owned sources and their listed staged copies.

Five rich native-helper variants pass on the final production bytes. Their
cleared-root runs are not falsely called walked-helper coverage. The separate
walked-helper witnesses, parent taps and controls identify their actual route.
Observer mutations (12) are reported separately. Qualified controls/mutations
also cover generated runtime relationships, five kernel mutations over the
54-check merge selftest, source/checker classification, actual method/while
parentage and method-context restoration. Translation-only counterfactuals are
not runtime evidence; unrelated setup failures and intermediate red runs are
retained but not counted as successful detections. Exact outputs and scopes
are in `mutant_verification.json`.

After this frozen release, the author clarified [Q59](https://gitlab.com/michael0xf/lmx/-/blob/b5ba91964caae3f48d49cb65f5c9fad8e255e1f6/LMX_blog/q/q59.md):
an ordinary named Structure has no explicit arguments. Thus the current
known-head negative row's text “not built yet” is stale diagnostic wording,
not an authorization to add arguments. The common resolved-call contract must
eventually produce the ordinary arity refusal. No code was changed after the
freeze to fold this documentation clarification into already measured gates.

Scope limits remain explicit: the accepted spelling `copy: merge Model` has
a separate receiver-resolution gap; the focused inputs use the currently
recognized nested Frame form. Arbitrary held-reference layouts, formal merge
operands, merge results as hidden inputs and cross-count occurrence selectors
are not closed here. In particular, a declared receiving model does not prove
the held descriptor's physical layout. These cases continue through the common
selector/use-edge projection, not a merge-only registry or hidden schema
Structure. See the [defect inventory](defects.md#merge-held-operand-layout)
and [next dependency](defects.md#admission-occurrence-selector-collapse).

<a id="site-visibility-release"></a>
## Source-site visibility and admission provenance: checkpoint e70689c

The source checkpoint is `e70689c2bebcdc92dcc52522d8d037c7cd2957ae`,
70 explicitly staged paths, based on documentation HEAD `e116f2b`.
Translator SHA256:
`F9A2D6E600CB301DD256F7C1E3A7C9E432C64F0511DB3F3E26C8BC2830578ABF`.
The parent fast-forwarded those exact bytes; unrelated documentation and
untracked files were not included. Stable remains unchanged.

Implemented through existing declaration identity and admission machinery:

- Source-site lexical selection and deferred replay retain method, source part,
  active hosts, declaration order and initializer exclusion. Type/read/write/
  address/indexed-root/sizeof consumers agree; structural path tails are not
  lexical lookups. Callee lexical fallback is distinct from caller priority.
- Repeated declarations select physical slots by original P0 declaration/name
  identity. Header type collection preserves its lexical environment; body
  consumers use the already resolved input model.
- The existing `ImplEntry` carries a nullable opaque module-lifetime layout
  token, compared only. Equal intermediate maps are not evidence of equal
  source layouts. No runtime name registry, new language type, per-map graph,
  hidden data graph or base Lmx/Array field is added.
- Genuine producers record source layout after construction, not on every
  read of a mutable own row. Received replacement values cannot inherit the
  old declaration's provenance. Copies do not inherit admission records.
- Native and walker reception share current-Consumer admission before
  publishing proof or storing the value. Unknown origin stays unknown;
  cached correspondence does not approve an unrelated later Consumer.
  ADMIT_AS uses one inline nine-cell header plus maps/alternatives/catches;
  all consumers migrated together, with no old-format fallback.

Acceptance directories are under `C:/Nyasha_Planet/LMX/build`:

| Gate | Result | Directory |
| --- | --- | --- |
| Focused | 107/107, 104 fixtures | `l2_harness/site_visibility_final_focus_20261001_01` |
| Kernel | 284/284, 105 selftests; admission32/table71 | `site_visibility_kernel_20261001_final` |
| Full generated | 1095 unique targets, 1047 OK, 48 FAIL | `l2_harness/site_visibility_full_20261001_03` |
| L3 | 11 suites, 295 checks plus four inventories | `l3/site_visibility_20261001_final` |

Compared by exact IDs with the released `71c4743` full gate: zero regressions,
removals or duplicates; 43 added rows all pass; 48 old failures remain.
The four old failures now passing are `unit_send_ref_root_fail`,
`unit_a3_capture_direct_vs_copy`, `unit_root_ref_other_refused` and
`unit_ref_formal_rebind_other_refused`. This is **not full-core green**.
Full03 contains `baseline_comparison.json`, `final_verification.json` and
`staged_verification.json`. Independent reviews rehashed all 70 live sources,
189 staged owned copies, 1269 staged LM2 inputs and 55 L3 source records:
zero mismatches. Documentation and whitespace checks pass.

Final mutation evidence is linked from the focused directory's
`final_mutation_evidence.json`; originals stayed unchanged. Under
`build/l2_harness`, the qualified groups are:

- `site_visibility_final_mechanism_mutants_02`: 12 compiler mechanisms,
  17 cases; 15 qualifying detections (six runtime cases in 12 modes and
  nine source-checker detections). Two invalid-C companion cases are
  explicitly uncredited. Every mechanism has a qualifying detection.
- `site_visibility_final_assertion_mutants_01`: 22 cases, 42 runtime
  executions (22 native, 20 actual root-walk), all compile/link successfully.
- `site_visibility_final_provenance_mutants_02`: nine generated runtime
  cases in 17 modes plus five kernel assertion failures, all valid builds.
- `site_visibility_final_receiving_mutants_01`: two runtime cases in three
  modes plus one observer-only relationship check, recorded separately.

No semantic mutant survived. Earlier interrupted groups and full01/full02
reds remain evidence, not redefined successes. Diagnostic expectation changes
preserve the original free-name location. Invalid valued-root tails were
removed from two sizeof negatives to expose the intended operand diagnostic;
the actual shared type-role scan/waits defect was then repaired. Pointer sizeof
checks compare a type with a value of that same type, not different C99 pointer
representations. Primitive-only type-frame support remains implementation debt.

Coverage limits: constructor/target creation remains native; the collision
witness genuinely walks observer/relay/caller, not those constructors. The
receiving witness walks `inspect`, while its raw layout observer stays native.
The sizeof witness walks the root transport, not its sizeof bodies. This
checkpoint does not close uniform native-word dispatch, whole merge-result
projection, transitive capture closure, C99 pointer-cell aliasing, compiler
metadata caps, all canonical graph construction, or §§8–8a.

<a id="bounded-indexed-expressions"></a>
## Shared bounded expressions and pointer actuals: checkpoint c8167af

The source writer's restored
`build/l2_harness/bounded_indexed_expression_corrective_final_20260930`
passes **131/131 targets, 128 unique fixtures**. Peer hashing matches all
128 fixture snapshots and all sixteen scoped source/header/harness/test
paths. The second full corpus, `bounded_indexed_expression_full_20260930_02`,
finished **970/1022, 52 FAIL**. Independent target-identity comparisons with
`assignment_rhs_full_20260930_01` confirm zero formerly green regressions,
the same 52 prior failures, both prior observer-fixture migrations green,
all nineteen added rows green, and zero removed rows. All three differences
from the intermediate full attempt below are repaired. Source checkpoint
`c8167af` contains the exact sixteen verified paths. `final_owned_manifest.json`,
`baseline_comparison.json`, `mutation_evidence.json` and `release_report.json`
in the full-run directory retain the bytes, commands and comparisons.
This is a completed development slice, not a green clean-kernel checkpoint.

Frozen translator SHA256:
`ED72B1CB8DFAA0D35AC1059A7C0A34E5FB02A962820599C78516AE16E450B430`;
compiler helper header:
`B29A607A837BE479312BF536F77CAAEFA93D2D8534EAF89A62E04235EB93C790`;
harness:
`3FCF195C4A136805000A755456796A2D0F0C05E416B69FEFC53515E2CC4BF7E4`.
No runtime implementation files changed. Earlier kernel/L3 results are
inherited evidence, not newly executed suites for this source slice.

The checker, type projection and emitter consume one borrowed, bounded
indexed-operand view over the existing source tree. Declaration initializers
carry exactly one complete expression span. Index operands are evaluated
once; a following call argument is outside the supplied span. Logical
lowering guards RHS preparation even when it contains no call, so an Array
load cannot be hoisted out of a short-circuited branch. The ordinary pointer
receiving contract now also checks call actuals, preserving type/depth/const,
null and opaque raw-C distinctions and subsequent structural admission.

The first full attempt, on the earlier `97022323…996270` source, finished
**964/1019, 55 FAIL**. Against `assignment_rhs_full_20260930_01`, two already
migrated fixtures became green, 52 previous failures remained, all sixteen
new rows passed, and no fixture disappeared. Three formerly green rows
turned red: two genuine address-checking regressions and an obsolete
initializer refusal. Their correction is part of the current focused slice:

- Existing graph-path addressing now shares one source/type projection
  between checking and emission. `l2_join_path` respects its existing count.
  Each computed address is captured into an ordinary typed temporary before
  a later actual can reuse path scratch; two distinct same-typed fields test
  this identity, not merely a path followed by a constant.
- Receiver operands participate in ordinary hidden-type dependency waiting;
  actual call results retain their own call boundary. Thus `@: dp` is checked
  after its hidden pointer type is established, without guessing a pointee
  or skipping the receiving contract. Reference-initializer name scanning
  likewise consumes the complete span through `l2_scan_fields`.
- The former P47 fixture now verifies a nested `int: q m\value` initializer
  with an existing Model and checked results 8 and 9. It does not revive
  implicit `Model: left` cloning. Its current held/walked callable route is
  not proof of complete native compilation; the separate explicit-merge
  actual/capture refusal remains recorded, not reclassified as a language rule.
- The old Array-decay fixture passes explicit `@buf[0]`, writes 13 after
  starting with 9 and checks the caller's changed cell. A separate negative
  keeps bare Array incompatible with int*. This does not implement ordinary
  whole-Array descriptor-value projection, described below.

Mutation checks cover wrong dynamic index, dropped multi-field initializer,
bypassed pointer-actual checking, eager pure logical loads, and actual-span
overrun, plus independent positive assertions. The pure-load observer checks
executed load placement; callable side-effect counters are separate evidence.
The corrective mutations remove receiver waiting, reuse shared path scratch,
ignore the path's count, or invert the P47 result. They all fail their intended
controls; the path identity failures compile and produce wrong results rather
than relying on an invalid access or compiler failure. All mutations were
restored before the 131-target run and the new full run.

At that checkpoint, remaining work included whole-Array value projection
(subsequently repaired below), Array-formal/walker projection,
own-reference candidate consumption, shared lexical-local
identity and hidden sources, callable actuals, C99 arithmetic and canonical
body/copy/native completeness. Focused success does not close those boundaries.

<a id="whole-array-address-repair"></a>
## Whole-Array descriptor addressing and lexical indexed lookup

The eleven-file source checkpoint is `e7935be`.
`build/l2_harness/whole_array_address_20260930_final` passes **92/92 targets
(89 fixtures)**: the preceding 58-fixture reference/assignment set, eight new
fixtures, and 23 adjacent Array/formal/path/hosted controls. This is a focused
gate, not a new full-corpus or kernel/L3 run. At this checkpoint the last full
result was 949/1003 on the earlier source slice below; the later measured
970/1022 result belongs to `c8167af`, not to these earlier bytes.

The common `L2Address` route now resolves an own Array to its existing
`VoidArray` descriptor through the actual owner slot. It does not return the
slot address, backing storage, first element, temporary copy or a new runtime
allocation. The descriptor ABI type uses the existing compiler type interner;
its borrowed spelling has translation lifetime and is freed/reset with that
interner. An empty Array still has its own descriptor, with zero size and
null backing. Addressing an explicit pointer cell adds one level as before.

The original runtime witness also exposed a distinct old defect: indexed
write selected the first same-named Array, while read/address selected the
nearer hosted binding. `_03/gen/unit_address_array_descriptor.c:114–149`
writes an inner char value into the outer int Array. Both literal and dynamic
index lookup now use `l2_resolved_own`, factored from existing formal/own
resolution. Resolve the nearest visible binding first, then test its category:
a nearer scalar or formal must not reveal an outer Array. Read, write,
address and own-Array length use that same selection. Dynamic index-name
lookup also reuses it, replacing a temporary heap allocation with a borrowed
source-text view. No new name index or Array syntax was introduced.

The new test-only observer independently traverses actual owner fields,
classifies their arena range, finds the expected descriptor, and compares
identity before dereferencing the candidate. Six counted observations cover
root, method and hosted int/char Arrays including empty cases. Additional
fixtures cover same-type literal/dynamic writes, scope restoration, a pointer
formal shadowing a root Array, nearer-scalar refusals and incompatible
descriptor pointer types/depth. Success is a checked result 7.

Mutation evidence: three assertion inversions fail at runtime with 91/81/83;
descriptor-to-slot and descriptor-to-backing substitutions compile and fail
the observer with 87; first-match lookup causes wrong-storage results 92/81,
wrong acceptance of two scalar-shadow negatives, and a translation failure
of the formal-shadow control. That last observation is not runtime evidence.
The malformed preliminary backing mutant failed C compilation and is excluded;
the corrected `backing2` mutant supplies the runtime result. All mutations
were restored before the final gate.

Independent peer and coordinator hashing matched all eleven scoped files
and all 89 selected fixture identities. `source_manifest.json` and
`run_evidence.json` preserve exact commands, paths, hashes and failed attempts.
Final translator SHA256:
`18FF13A82374814922DE6EB3A3C860CD51BF52C6E9B61995258C1C8E4AC4A0F9`;
Git blob `4e62d5666dad5f2bed2f89f106a03fb724efb26e`.
Harness SHA256:
`90693C3F76CADBADB0C157F2674F5748171F883013C977C04293C8A814EE73D5`.

Remaining boundaries are explicit. Generated-walker whole-Array addressing
and Array formals are not implemented by this patch; traversing owner fields
in the test helper does not prove the canonical single-body graph. Three
pre-existing source-expression refusals are preserved in the earlier attempts:
`_06` dynamic indexing inside OR (`unit_array_index_shadow`, 13:56), `_07`
dynamic-index declaration initializer (13:9), and `_06` direct `@element`
in a multi-argument L2 call (`unit_array_index_formal_shadow`, 13:23).
The final controls isolate the indexed-write/formal-shadow behavior with
supported expressions and an explicit pointer intermediate; those controls
do not certify the refused forms. Their general expression/actual-span
repair was subsequently verified in `c8167af` above; the old attempts remain
evidence of the defect, not newly imposed language restrictions.

<a id="bounded-indexed-expression"></a>
### Shared expression-span repair: original preflight, completed in c8167af

Read-only inspection of blob `4e62d5666dad5f2bed2f89f106a03fb724efb26e`
locates a shared producer/consumer split. `l2_expr_span` already counts flat
`values [ i ]` as four fields and `@ values [ i ]` as five, and the call
checker passes the correct actual span. But `l2_own_index_tail` accepts only
literal flat indices, whereas `l2_dyn_own_index` handles dynamic indices in
joined atoms. The flat checker has a root-only dynamic fallback; the flat
emitter retains the literal-only assumption. The address check mistakes a
non-null next field beyond the supplied span for pointer arithmetic.

The general declaration records the full candidate span, but
`l2_own_decl_ty` rejects more than one candidate field, and initializer
check/conversion/emission consumers hardcode a single field. Four fields
that constitute one index expression are not four initializer arguments.

The resulting source ticket shares bounded indexed-operand classification
across these consumers, preserve the selected lexical binding and actual
element type, and never consume the following expression or argument. An
initializer must be exactly one expression and all its fields must reach
ordinary checking, conversion and evaluation. Reuse existing parser nodes,
index semantics and receiving contracts; no Array declaration mini-language,
root exception, extra evaluation, L2 bounds check or Q58 decision belongs in
this repair. The forthcoming callable-actual projection consumes this result
rather than adding another index/address recognizer.

<a id="whole-array-value-projection"></a>
## Shared whole-Array value projection: checkpoint 5f11b50

The ten-file source checkpoint `5f11b50` is published. Restored focused run
`build/l2_harness/whole_array_value_20260930_final` passes **140/140 targets,
137 unique fixtures**. Full `whole_array_value_full_20260930_01` finishes
**977/1029, 52 FAIL**: exactly the same 52 inherited failures as
`bounded_indexed_expression_full_20260930_02`, seven new passing rows, zero
regressions and zero removed rows. Parent and independent peer recomputed
all ten live-file hashes, nine staged owned source/header/fixture hashes,
and the target-identity comparison. The harness is hash-recorded rather
than copied into the fixture snapshot. This is not a green clean-kernel gate.

Translator SHA256:
`C3E4535F6070F83FB44492BDA904E6675892416943E6E1BE4462228E0A0AB0ED`;
harness:
`13CC514EEDBD368A0B11F5FE7BD390AB3EB48BDBAE6A1E0212202E085FF8D4FB`.
The full directory contains `final_owned_manifest.json`,
`baseline_comparison.json` and `release_report.json`; the focused directory
contains `mutation_evidence.json`. Runtime sources did not change;
kernel/L3 evidence is inherited, not a newly executed run for this slice.

The ordinary value type now comes from `l2_value_ft_of_own`, while own-storage
codes remain unchanged. Previously `l2_colon_bound_ty` returned the storage
code through `l2_ft_of_own`, and the bare-own branch of `l2_prep` emitted
backing through `l2_emit_array_ptr`. The active
[L2 argument contract](../docs/spec/L2_spec_en.md#copy-merge) requires the same
descriptor reference for the nonprimitive Array value, not implicit C decay.

`l2_emit_array_desc` factors the common descriptor load from
`l2_emit_array_ptr` and `l2_emit_array_length`: it selects the actual own cell
with `l2_own_from_expr`, reads its reference and projects `VoidArray*`.
Bare-value emission returns that descriptor. Element consumers continue
through `descriptor.data`; length continues through `descriptor.size`.
No allocation, copying, descriptor rebinding or call-only special case was
added. Both host/current-own branches of `l2_colon_bound_ty` use the value
projection. Element types, constructors and the separate dynamic-input ABI
remain unchanged. `@: c.VoidArray` and
`l2_array_desc_ty` already use the same existing foreign type interner;
normal C99 pointer compatibility then admits `void*` and refuses `int*` or
an extra level. No C-name allowlist is involved.

The pointer-element witness also exposed the separate fixed four-type list
in `l2_elem_ptr_ty`. It is removed. `l2_indexed_type` now obtains an addressed
element's exact type from `L2Declaration.contract.operand` through
`l2_contract_formal`, then uses `l2_address_type` to add one level while
preserving qualifiers. It does not derive an address from a promoted numeric
read type. No syntax, dimensionality, index or runtime-layout rule changed.

Runtime witnesses observe descriptor identity in initialization, assignment,
return, typed actuals and raw-C actuals; the observer locates the arena
descriptor independently before dereferencing the candidate. They check
empty/nonempty descriptors, backing identity, hosted/scalar/formal shadowing,
once-only index evaluation, and write-through of an addressed pointer element.
Depth/const/no-decay negatives remain checked. Seven deliberate mutations in
six runs produced ten intended detections: six runtime failures, two positive
type refusals and two wrongly accepted negatives. They cover assertion
inversion, backing substitution, dropped initialization, old storage-as-value
typing, extra pointer depth and wrong outer binding. All were restored before
the final focused/full runs.

Array formals, general hidden Array inputs, explicit occurrence/whole graph
paths and genuinely walked descriptor expressions remain separate boundaries.
Native receipt by an ordinary descriptor-pointer formal does not prove them.
Imported UCHAR/unsupported element contracts were not expanded. The obsolete
generated comment claiming pure logical RHSs remain unguarded was corrected
in the tested `c8167af` slice; it is no longer pending work here.

<a id="own-reference-cell-reception"></a>
## Common reference-cell initialization and rebinding: checkpoint 74df17d

The nine-path source checkpoint contains the translator, walker, existing
reference selftest, harness and five new fixtures. Source was tested at
`5f11b50` plus exactly these changes; fast-forwarding the disjoint docs to
`2cc1b5e` before commit did not change any of their hashes. The final manifest
and independent review match every owned path to its pre-mutation freeze.

Implemented through shared contracts, not a special root route:

- Own declarations use the receiving checker before the new occurrence is
  visible. `l2_emit_reference_value` is shared by reference initialization
  and stores; `l2_rw_reference_value` builds the corresponding retained
  value. Omission and explicit zero are reached initialization operations,
  not merely initial zero-filled allocation. Candidate evaluation occurs
  once, admission precedes storage, and refusal preserves the old binding.
- `l2_reference_descriptor` consumes the resolved operand category. A bare
  Structure candidate yields its descriptor without executing its body;
  a returning callable formal supplies its result, not its own descriptor.
  The old spelling-specific `l2_rw_ref_bind` is removed. Existing
  `SET`/`SET_OF` and `PUT`/`PUT_OF` retain working-versus-physical semantics;
  direct Structure-slot `PUT_REF` remains a different storage operation.
- `l2_contract_model` projects the original return contract, including
  `@: Model`; walked CALL uses `l2_ret_cell_ty`, not an unknown-to-int
  fallback. Typed null is an ordinary typed literal cell, not a new graph.
- Common field-path resolution carries the selected own-row identity,
  pointer type and referent model without a second name lookup. A direct
  Structure slot stays direct; an intermediate pointer-value cell opens
  once. `l2_path_contract` supplies ordinary receiving/admission before
  explicit physical writes. The three hosted fixtures keep leaf/deeper
  path observations and actual WalkRoot execution.
- `lmx_walk_reference_word` gives EQ one reference-value projection using
  `void *`, not a pointer-to-integer comparison cast. A pointer cell opens
  once, the held referent stays opaque, and direct descriptor/null identity
  is preserved. Numeric comparisons and structural admission stay separate.

Measured acceptance:

| Gate | Artifact under `build/` | Result |
|---|---|---|
| Restored focused | `l2_harness/own_reference_reception_20260930_final` | 184/184; 181 exact fixture files |
| Kernel | `l2src/own_reference_reception_20260930_01` | 281/281; 104 selftests; reference selftest 22/22 |
| L3 | `l3/own_reference_reception_20260930_01` | 11 suites, 295 checks and four inventories |
| Full generated | `l2_harness/own_reference_reception_full_20260930_01` | 982/1034; identical 52 previous failures |

The full comparison against `whole_array_value_full_20260930_01` has five
new green fixtures and zero regressions, fixes or removed identities. All
1031 actual full fixture files match their live source; the remaining row
is intentionally missing input (`unit_p50_missing_input`), not a lost file.
Full generated remains RED and stable is not promoted.

`l2_harness/own_reference_reception_evidence_20260930/release_report.json`
records the commands and exact boundaries; `final_owned_manifest.json`,
`full_comparison.json`, `l3_evidence.json` and `mutation_summary.json` retain
the detailed evidence. Four source assertion inversions yield seven runtime
failures: non-vacuity checks, not generator-fault tests. Separately, fourteen
meaningful generated-C mutations compile/link and fail at runtime: twelve
reception/evaluation/reset/admission/storage cases and two EQ projection
cases. A preliminary bare native model-call injection survives because it
omits the call's required publication checkpoint; it is retained as
inconclusive and excluded. The corrected ordinary-call mutation is detected.

Remaining boundaries are not hidden by this checkpoint. The callable-formal
result fixture proves native result identity and producer counts 1/2; it
does not close general walked callable-formals. Diagnostic `_13` retains
the measured local `ref\value` refusal, queued with shared lexical-local
identity; `_14` and the final fixture do not claim field-path coverage there.
Portable pointer operations, Array formals, canonical graph/copy and Q58
remain independent open work. Re-entry publication suppression, pending at
that checkpoint, is repaired in `0c5dd61` below.

### Original preflight and diagnostic history

The instructions below preserve the pre-checkpoint analysis and dependency
discoveries; they are not an additional outstanding implementation ticket.

Read-only audit of `OWN-REFERENCE-CANDIDATE-LOSS`: method-local null
initialization/rebinding already uses the shared contract correctly, but
the own-cell declaration branches discard the candidate and the retained
graph's `l2_rw_ref_bind` accepts only the spelling `@ v`. This is an
implementation divergence, not a root-specific language rule.

Reuse the existing declaration, receiving-value and cell machinery:

1. `l2_check_body` must apply `l2_check_reference_init` to an own reference
   declaration too. Resolve its initializer in the preceding environment
   and bind the new occurrence afterward, as for ordinary declarations;
   early registration must not make the new binding visible to itself.
   The current generic `l2_scan_reference_init` already consumes candidate
   spans, so do not introduce another initializer scanner.
2. Factor candidate normalization, single evaluation, letter payload handling
   and `l2_emit_receiving_admit` from `l2_emit_reference_declaration`.
   Ordinary native local declarations and own-cell stores use that same
   result. Store only after successful admission. The receiver's omitted
   initializer is its default zero ([L2 §18](../docs/spec/L2_spec_en.md#lowlevel-address)),
   not permission to preserve a value from a preceding execution. Normalize
   omission and explicit zero to the same null candidate at each reached
   declaration. Preallocation alone proves only the first initial state;
   re-entry or a repeated loop-body declaration must clear an old nonnull value.
   Null does not require structural admission or construct a model instance.
3. Replace the shape-specific `l2_rw_ref_bind` with one reference-value store
   builder used by declaration candidates and later assignments. Existing
   `l2_rw_write`, `l2_rw_bind_op`, `l2_rw_admit` and value nodes provide
   `store -> ADMIT -> candidate`. Keep `l2_rw_write`'s existing storage choice:
   `SET`/`SET_OF` updates a cached working value and ordinary checkpoints
   publish it; `PUT` writes an uncached pointer-value cell. Native emission
   similarly uses `l2_own_store`, not an unconditional direct-cell write.
   Neither route may use `PUT_REF`, which belongs to a direct Structure slot.
   Use the same helper in count and emission passes, preserving §7b.
4. Existing walker PUT accepts a Structure reference or null in a pointer
   cell; admission resolves/unwraps pointer cells and null. No new opcode
   is needed for a null reference literal: an ordinary `LIT` can hold a
   typed null pointer cell allocated through the existing cell constructor.
   This is a typed literal operand, not a hidden context Structure. Preserve
   the current integer-zero representation in unrelated numeric/reference
   comparison expressions.
5. Project a named Structure candidate to its existing physical occurrence
   through the ordinary `AT`/path/reference machinery. Do not execute it to
   obtain a reference. Typed-pointer inputs and paths use their existing
   value nodes. General callable-method/formal projection remains the
   separate callable-actual dependency; this slice must not claim it solved.

Acceptance must run the same retained program both natively and with its
actual native word cleared. Initialize from a compatible existing B, compare
identity with B and verify that B's body marker did not run; then clear to
zero and rebind to A. Test incompatible candidates at declaration and later
assignment, preserving the prior pointer after a caught refusal. Require
an attached executable store/admission/candidate chain, not token presence,
and exactly one candidate evaluation. Observe working values during execution
and graph-cell values after the existing publication checkpoint separately;
do not demand immediate graph mutation for a cached bare assignment. Include
omitted-versus-explicit-zero declarations reached again after a nonnull binding,
not just fresh zero-filled allocation. Mutants dropping the declaration step,
executing B, bypassing admission, choosing direct-slot storage, storing before
admission or duplicating evaluation must fail. Add direct named-model null
controls beside the existing machine-local and primitive-pointer controls.
Canonical-body/copy and Q58 classification remain separate work.

The hosted reset witnesses exposed a shared field-path representation gap
in diagnostic `own_reference_reception_20260930_06`: `while\ref` and
`for\ref` refuse before execution. Own direct Structure slots and explicit
pointer cells were collapsed to kind 3, although native and walked paths
interpret that representation differently. This dependency is part of the
same repair, not a reason to remove physical-cell observations. Carry the
already-resolved own row through the ordinary segment dispatcher, preserving
both its closed pointer contract and its pointee model. Direct slots stay
direct; only an actual intermediate pointer cell is dereferenced. Keep a
deeper hosted `while\ref\value` control and a direct nested Structure path.
See [OWN-REFERENCE-PATH-REPRESENTATION](defects.md) for the measured defect.

<a id="portable-reference-value-projection"></a>
### Follow-on: portable reference values in the walker

The initial read-only audit at source checkpoint `0c5dd61` distinguishes existing storage from
missing expression projection. Pointer cells already use
`LMX_TYPE_POINTER_BASE + closed-unit type id`; working-value load/publication
and graph copy preserve their pointer payloads generically. `LIT`, `AT`,
`ARG` and `OWN` already return physical values or cells. This does not mean
all portable reference expressions are implemented: `DEREF`, pointer
`PUT`/`PUT_OF`, catch binding and pointer-element `ELEMPUT` still contain
Structure-only operand tests; `lmx_walk_arg_write` chooses reference versus
numeric behavior from the candidate's category rather than the input contract.
Translator reference-own construction and binding are also limited to named
Structure models. These are implementation gaps, not new language restrictions.

The named-Structure/null initialization repair above is dependency-closed.
Its null literal is a real typed pointer cell holding zero: existing `LIT`
returns that cell, structural `ADMIT` unwraps it to null, and `SET`/`PUT`
stores null. A missing LIT child or the numeric cell made by `l2_rw_lit(0)`
is not that representation. No new null opcode or context graph is needed.

Generalization must simplify the existing value route, not add a defensive
type-validation layer:

- `DEREF` obtains the pointer word from its operand and returns the nonnull
  held address. A held value need not be a Structure. Its numeric, Array or
  field consumer performs the category dispatch that its operation requires.
- `PUT`/`PUT_OF` still distinguish a pointer-value destination from a numeric
  destination. A pointer destination stores the already converted/admitted
  reference, including null; it does not re-run structural admission or
  restrict the referent to Structure. Pointer-element `ELEMPUT` follows the
  same rule after ordinary element representation selection.
- Keep `lmx_walk_admit_resolve` Structure-specific: that helper belongs to
  structural implements, not to generic reference loading. Keep `PUT_REF`
  separate: it writes a direct Structure child slot, not an explicit pointer
  cell. Array descriptor and numeric-domain dispatch remain their ordinary
  operations; do not replace them with unchecked reinterpretation.
- Use the existing resolved receiving contract and closed type for static
  pointer compatibility, depth and qualifiers. Do not create a C-name registry,
  runtime name table or repeated checks of facts already established by the
  translator. `l2_type_parts`, `l2_address_type`, `l2_pointer_compatible` and
  `l2_check_receiving_value` are the common source-side mechanisms.

Formal reference storage needs a separate identity step. The existing
signature args-part already holds each input's type witness. Extend activation
storage rather than allocating a persistent graph companion. Under the selected
value-storage ABI below, `f.args[k]` points to transport storage, not directly
to the logical referent; an address-taken genuine pointer formal needs its own
stable pointer-value cell, initialized from the transported value and retained
until activation return. A nonprimitive signature formal still designates its
actual descriptor, including the synonymous `@: A b` signature spelling; it
is not an explicit body pointer binding. Allocate the activation's argument
tables before nested-call scratch marks, so forwarding cannot rewind the
caller's storage. Loads, reassignment and `@p` must use one identity. Scratch
is not an arena pointer domain: carry the already-known formal operand type
rather than pretending range lookup can recover it. A permanent arena cell
is not a substitute for activation lifetime. These paths require fresh
source-to-runtime witnesses; the older numeric scratch-cell precedent does
not prove them.

Semantic Array formals likewise need their declared descriptor/element
contract projected through the existing input witness. `l2_input_is_descriptor`
explicitly lacks that case today. The raw ABI spelling `c.VoidArray*` alone
does not establish an Array element contract. No C-name-specific inference
may fill the gap.
The earlier source-side boundary is also missing: at source checkpoint
`0c5dd61`, `l2_contract_leaf` accepts reference/const layers but returns no
leaf for Array contract kind 1, so `l2_contract_formal` rejects it before
`l2_typed_formal` produces an input. Updating the descriptor predicate alone
cannot implement Array formals. Preserve the already-parsed Array/element
contract through resolution, input metadata and native/walker consumers;
body-Array reference tests do not prove this signature path.

Read-only closure design: project the existing `L2TypeContract` tree recursively
into its semantic contract, physical ABI type and value category. Array(T)
has descriptor-reference ABI while retaining T, its qualifiers and any nested
receiver contracts; `l2_array_desc_ty()` alone erases those distinctions.
Access a formal's normalized contract through its existing declaration
metadata, not a new runtime registry. `l2_typed_formal`, signature comparison
and receiving checks consume that same contract. Descriptor classification
must distinguish graph and Array inputs; `l2_rw_input_witness` supplies a real
Array-domain witness rather than its present Structure fallback.

One resolved Array binding then feeds native and walker `length`, backing,
index and address consumers. The existing `L2IndexedOperand` remains the
index expression; formal versus own is an ordinary storage-location choice,
not another Array parser. Call transport boxes the descriptor reference once.
Current runtime typed ARG, `lmx_walk_array_from`, LENGTH and ELEM already have
the relevant descriptor operations; their existence does not prove the missing
source contract projection. Check an Array formal forwarded through another
method, descriptor identity via `@`, length, element read/write and one-time
index evaluation in native and actual walked execution; include empty Arrays
and incompatible element/depth/qualifier contracts. A bare raw-C `VoidArray*`
cannot acquire these semantic properties by name inference. This Array-formal
closure is queued separately from the initial portable-reference witness.

<a id="descriptor-reference-follow"></a>
#### Remaining descriptor-reference following boundary

The typed pointer repair does not yet make an explicit reference to a
Structure or Array a complete source-level referent expression. Read-only
inspection of its working translator found `l2_ptr_type_word` lowering the
physical representation to `Lmx*` / `VoidArray*`, then `l2_indirect_type`
attempting a forbidden foreign aggregate-by-value type at the final
dereference. The runtime's DEREF/place descriptor branch already returns the
held descriptor, but source lowering cannot supply that semantic contract.
The ordinary call-head paths likewise do not yet invoke an explicit
reference's referent. This is distinct from the already recorded `ref\field`
path gap and from the separate definition-resolution work clarified by Q58.

Close this through the same semantic-contract/category projection as Array
formals and general receiving/call resolution. A graph descriptor remains a
reference value; do not repair it by inferring semantics from the C names
`Lmx` / `VoidArray`, copying a C aggregate, or adding a special prefix parser.
The legacy native prefix fallback can still spell a raw dereference after
typed projection refuses; audit and remove that bypass as the shared route
lands. No positive source/runtime witness of this descriptor-follow route is
claimed here. It remains required before clean-kernel, even if the initial
primitive/pointer-cell value-transport slice lands separately.

Sequence after named references: resolve the value/address representation
dependency below before lifting the generic operator restrictions; lower
declared primitive/pointer-depth references through the shared receiving
checker; complete formal-cell identity; then Array formal/descriptor and
pointer-element value projection. Prove each
source witness natively and by actually walking the same retained program.
Tests must distinguish pointee writes from cached bare values and normal
checkpoint publication, pointer-cell rebinding from pointee mutation, exact
depth/const rules, and unchanged descriptor identity. Negative source tests
exercise real receiving contracts, not corrupted internal graphs requiring
new defensive validation. L2 address arithmetic is outside these portable
L3 tests. This work is required before clean-kernel; the earlier native
descriptor tests do not claim to cover it.

#### Representation dependency: preserve value versus address

Follow-up read-only inspection found that the operator restriction cannot
be removed correctly by classifying the raw result alone. For example:

```text
int: x
@: int p @x
@: void a p
@: void b @p
```

Both receiving contracts are `void*`, but a receives the address held by p,
whereas b receives the address of p's pointer-value cell. If both producers
are lowered to the same AT of that cell, neither the receiving type nor the
cell's arena domain can recover the lost distinction. Explicit `@p` is not
yet lowered there; this is a dependency to implement, not a claim that the
current generated graph already supports both cases. Typed-null LIT,
pointer OWN and pointer ELEM also currently return different cell/held-word
representations. An opcode heuristic such as "AT preserves, LIT unwraps"
is not a general solution.

The source-side `L2Address.type` and `l2_rw_reference_value`'s pre-conversion
`source_ty` retain the missing information. CALL already carries a result
type witness, and a callable's args-part carries the input witnesses.
The evaluator currently returns only raw `void*`; `LmxWalkValue` carries
`ref`, `number`, `present`, without a general closed source type. The next
source slice establishes one coherent typed temporary result through the
existing recursive evaluator, reusing/extending `LmxWalkValue` rather than
adding a second evaluator. Preserve presence, source closed type/value
category and payload through recursive evaluation and saved activation/call
results. Project a pointer-value cell exactly once at its producer; an
already-held reference must never be reclassified and unwrapped because its
pointee happens to be another pointer cell. Keep pre-conversion source
identity until projection; widening to `void*` cannot erase it early.
Activation scratch retains its declared type without being misrepresented
as a permanent arena cell.

Source lowering must retain the same distinction before building the graph.
The old `l2_rw_tokens` joins path/index fields into a synthetic atom;
`l2_rw_index_run` accepts only an atom index, and `l2_rw_texpr` uses a fixed
63-token limit. That view loses a bounded flat address operand or a composite
index. Replace it with compiler-owned operand records borrowing the original
first field, field count and source node, consumed by the existing
precedence/type/emission recursion. Reuse `L2Address`, `L2IndexedOperand` and
the shared operand-span rules; do not add an address-only parser or copy the
AST. Size the token/operand view from the actual source span and remove the
superseded recognizers. Preserve arithmetic, short-circuit evaluation,
one-time index evaluation and count/emission parity. This removes the
touched 63-token cap, not every other recorded implementation limit.

Use one shared physical-place resolver for the already-defined address
operation and ordinary place consumers. Factor existing AT/OF/ELEM location
calculation; do not duplicate value evaluation. Resolve indexed addresses
before loading a pointer element's word or interning a char value. Addressing
an own declaration selects its real graph cell, not the working cache, and
does not publish or dirty that cache. A general address graph operation may
represent `@`; it is not new language semantics or a per-type exception.

Normalize the existing physical `PUT` operation to
`[PUT, place-expression, value]`. AT/OF/ELEM/DEREF supply the same resolved
place used by addressing, so a write through `\p` does not need a new STORE
opcode or a holder-only fallback. Migrate all generated producers and
handcrafted runtime fixtures together; remove superseded physical-store
routes when they have no callers. Keep working-cache SET operations and
direct child-slot `PUT_REF` distinct. Preserve established evaluation order,
once-only evaluation, receiving conversion/admission before mutation, and
unchanged state on failure.

Pointer body declarations must use the ordinary own-declaration contract,
real graph value storage, and working load/dirty/publication path for every
resolved pointer type; named-Structure pointers cannot be a special storage
class. Signature formals remain governed by the separate rule above. Source
inspection during this slice also found `l2_own_cached` disabling a pointer's
cache merely because an address-taking scan found its name. Remove that
scan/memo policy: `@p` selects real graph storage without changing whether
bare `p` uses its working value. Preserve unrelated catch-binding policy.
Test a pending pointer cache and a direct write through its graph address,
then the ordinary checkpoint; address-taking itself neither dirties nor
publishes the cache.

The closed implementation boundary includes AT/OF, OWN/OWN_OF, LIT, ARG,
ELEM and CALL/EXEC/PRIM producers; SET/PUT/ELEMPUT, ADMIT and EQ consumers;
RET/body-last-result and call transport. Convert at the existing native ABI
boundary using its signature/rtype. Numeric destination passing may stay,
but a pointer-sized result cannot be written into an int scratch destination.
Typed null remains a present reference value, not void or a missing hidden
argument; argument-presence handling must preserve that distinction too.

Read-only design review rejected a standalone REF wrapper returning only
raw `void*`: it loses the category immediately and forces EQ/RET/ARG/CALL to
guess again. This is an implementation decision, not an author question.
Do not retain a legacy adapter, per-PUT/SET exceptions, a runtime name/type
registry or a companion graph. Reuse existing closed type witnesses and
activation storage. Replace the bounded `lmx_walk_reference_word` projection
at the common boundary rather than keeping it as a parallel fallback.
The first acceptance matrix must distinguish the two `void*` results above,
null, primitive/Array/Structure referents and higher depth, including EQ and
transfer across a call; only then can the generic stores be claimed fixed.

#### Selected internal argument transport and PRIM contracts

The typed result must survive the call boundary too. The old raw argument
array uses zero both for an absent hidden input and for a supplied null
reference; a typed evaluator cannot reconstruct presence after that loss.
The selected repair uses one value-storage convention for native trampolines
and primitive callbacks: `refs[k] == 0` means absent; otherwise `refs[k]`
points to storage of the declared argument value. That storage can itself
contain a null pointer. Scalars use their declared C99 width. Object-reference
values use a canonical `void *` transport box: convert the pointer value into
that box and take the box's address, rather than treating the address of an
`Lmx *` or `int *` variable as `void **`. The receiver loads the canonical
box once and converts the held value to its resolved pointer type. This does
not change the actual language storage selected by `@p`. No sentinel, parallel
presence registry, old unboxed-reference branch or pointer-domain guessing
is added. This is internal transport, not by-value copying of an LMX graph.

All producers and consumers migrate together, including direct send,
capture/model construction, held-call adapters, foreign-pointer trampolines,
`receive_if`, and merge model/map/into-map callbacks. Merge sources must be
read as values from their argument storage, not by reinterpreting `refs + 1`
as the old array of descriptors. Same-named graph child arrays elsewhere are
not call-argument arrays and must not be mechanically converted.

All seven translator PRIM construction families currently set their
`LmxPrimitive.signature` to zero, although translator metadata already knows
their contracts. Emit the ordinary physical args/return-parts shape from
those resolved contracts: typed argument witnesses and an empty or typed
return part. Runtime primitive fixtures require the same contract. A
successful non-void reference result is present even if its payload is null;
an empty return part is void. Marshalling follows these witnesses, never the
callback's address, spelling or opcode. Root/named-Structure procedures do
not thereby acquire source-level signature parts: their existing hidden-input
ARG witnesses must retain the resolved type without mistaking source body
fields for a signature or adding a companion graph.

The CALL operation's existing contract operand likewise carries the ordinary
args/return contract, replacing its result-only witness. Derive it from the
declared/prepared callee inputs; no-header procedures use their already
resolved compiler input metadata. Preserve D-04 wrong-arity rejection and
D-73's unused trailing formal: neither the number of supplied values nor
the ARG nodes actually used by a body define its input contract. Migrate
handcrafted CALL fixtures with their genuine callee contracts. This metadata
belongs to the call operation, not to a second callable graph.

An argument transport box is not an addressable formal's language storage.
A signature descriptor formal continues to designate the actual descriptor.
An address-taken primitive/reference formal needs its own activation-lifetime
cell; it must not expose a borrowed caller box as that cell. The acceptance
matrix includes a supplied null hidden input with a non-null lexical value
available, and the corresponding genuinely absent input. Check both actual
native and walked execution. The selected ABI is planned here until its
source, direct consumers and fresh gates land together; old checkpoint ABI
descriptions remain historical evidence, not the new contract.

#### Narrow diagnostic evidence, not a release

`build/l2_harness/portable_reference_typed_eval_20261001_07` is green:
4/4 targets, translator source blob
`681868728861997aa3b4fc55ddc33d0fffa41e75`, translator SHA-256 prefix
`EA392B2B7485636F`. `unit_portable_reference_values` has 17 walked checks
and a nonzero success result of 7. The same executable ran natively and with
the actual root native word cleared. The fixture distinguishes `p` from
`@p`, preserves pointer value through `void*`, and distinguishes addresses of
two equal-valued primitive cells. Independent read-only review traced the
checked result through the generated graph.

This is not acceptance of the entire pointer/ABI slice: assertion inversions,
mechanism mutants, physical-place stores, char/Array identity, null versus
absence, formal lifetime/forwarding and direct ABI consumers still require
their own results and the fresh full gates. `_09` retains a generated-L1
parse failure in the added places fixture while the values fixture remains
green; it is not a successful runtime test of places. All broad checkpoint
claims above still refer to `0c5dd61`, not this mutable working tree.

`portable_reference_typed_eval_20261001_11` subsequently passes 5/5 targets
with both values and places fixtures, translator blob
`b17715c1230f1e366f6864984a23c27e05755c67` and SHA-256 prefix
`DB57A05BEB885F7E`. Both fixtures run natively and with the actual root native
word cleared. The places fixture distinguishes held pointer-cell addresses,
physical indirect stores, pending working value versus graph cell, and a null
store. Independent review confirms removal of the address-taken cache scan
and its memo without changing the separate catch-binding policy. It does
not yet assert the graph value after a checkpoint; dirty publication,
clean-no-overwrite and address-alone-clean controls remain required.

That review also found native indirect stores validating a primitive
conversion without emitting it, and dereferenced higher-depth Structure
references losing the receiving model. Both repairs belong to the same
resolved receiving/place path: conversion and structural admission before
store, evaluated once, with failure leaving the previous value untouched.
They are implementation defects, not a request for new reference semantics.

`portable_reference_typed_eval_20261001_16` passes 7/7 targets, adding a true
`@: int` formal/return witness to the previous three. Translator source blob:
`7c351403c9236172a47278d4ba7606699af0bb47`; executable SHA-256 prefix:
`2C9506999E66FE56`. The common return-contract projection replaces the old
separate return-form recognizers; closed type interning no longer confuses
lexical type spelling with binding-name keyword rejection. The fixture checks
first-use forwarding, stable callee-owned pointer-formal storage distinct from
the caller cell, reassignment, and null return/forwarding.

Its first run reaches generated typed native bodies directly; its second
clears the actual root native word and asserts all three helper method words
are empty before walking. This proves those two body routes, not every ABI
crossing. A walked caller entering native pointer trampolines still needs an
additional run with method native words retained. `_13` already added the
post-checkpoint controls missing from `_11`; independent review confirms the
dirty publication and clean/address-alone non-overwrite observations. Fresh
full gates, direct runtime-test migration and mutation checks remain pending.

#### Broad ABI migration diagnostics, 2026-10-01 (historical intermediate runs)

The following runs test the mutable portable-reference working slice, not a
released checkpoint. They do not replace the last full `0c5dd61` baseline.

- `build/l3/portable_reference_typed_eval_20261001_diagnostic02`: all eleven
  suites pass, 295 checks plus four type-budget inventories. Direct mail and
  thread primitive consumers now supply physical input/result contracts and
  canonical reference boxes; budget capacities were not increased.
- `build/l2src/portable_reference_typed_eval_20261001_diagnostic04`: 284
  targets, 283 pass; the remaining new transport self-test fails to link due
  to a duplicate `lmx_implements` definition. The explicit predef repair is
  subsequently tested in `build/l2src/portable_reference_transport_probe_20261001`:
  16/16 checks. The whole kernel must still rerun on the repaired source.
- `build/l2_harness/portable_reference_typed_eval_20261001_expanded01`:
  210 targets, 175 pass, 35 fail. All newly added portable-reference cases,
  including held-call results, pass. None of the 35 failing fixture identities
  belongs to the previous full gate's 52 failures: they cannot be accepted as
  inherited full-gate debt.

Independent review separates these 35 failures into 26 production regressions,
six outdated representation observers, two old cache-reload expectations,
and one masked refusal diagnostic. Production repairs must retain structural
admission metadata in the shared own-declaration path, consume declaration
wrappers without treating them as dynamic names, preserve resolved raw-C
member types, use the existing L2 pointer-arithmetic classifier, and allow
discarding a numerical body-last result at the common walked-call boundary.
Replacing runtime refusal with a changed text needle is not acceptance.

The six representation observers pin former local names or the old
result-only CALL/PRIM shape. Their replacements must still observe reachable
SET/SET_OF and admission operations, execute the intended program, and retain
failure-preserves-binding checks. The Array-field capture negative case must
reach its intended refusal, not fail earlier with an unrelated generic error.

`unit_address_reference_cell` and `unit_address_path_actual_span` formerly
expected an indirect write to reload the caller's bare pointer automatically.
That contradicts the existing [working-state rule](../docs/spec/LMX_semantics.en.md#publication),
not a new rule selected for this migration. Both witnesses must instead
assert the changed physical cell **and** the retained bare working value,
while preserving pointer-depth checks. Do not restore address-taken cache
disabling, add an implicit reload, or remove the physical-write observation.
These intermediate requirements are discharged by the release below;
the original failing artifacts remain as diagnostic history.

<a id="portable-reference-release"></a>
#### Typed-reference/ABI release: checkpoint 71c4743

The exact 63-path source slice was committed as
`71c4743d89e39160450e9de37dde6bea68bad4f8`, after independent verification
and a documentation-only fast-forward. All released live SHA256 values and
staged Git blobs match `owned_manifest` in
`build/l2_harness/portable_reference_typed_eval_full_20261001_02/release_report.json`.
The report also retains explicit paths, commands, comparisons and remaining
boundaries. This is a development release, **not** a clean-kernel checkpoint.

- Full02: **1052 targets, 1000 OK, 52 FAIL**. The failure identities are exactly
  the old 52 from `reentry_publication_full_20260930_01`; all twelve new rows
  pass, with no removed/duplicate rows or formerly-green regressions.
- Corrective focus: `portable_reference_typed_eval_20261001_corrective_final`,
  **249/249 targets, 246 fixtures**.
- Kernel: `build/l2src/portable_reference_typed_eval_20261001_kernel_final01`,
  **284/284, 105 executed selftests**; call-destination 14/14, reference PUT
  22/22 and value transport 16/16.
- L3: `build/l3/portable_reference_typed_eval_20261001_final01`, **eleven
  suites / 295 checks plus four inventories**. Type-budget limits unchanged.
- Independent audit rehashed all 63 owned paths, 188 staged source references
  and 1111 staged LM2 inputs; no source drift. All gate processes terminated.
  Documentation and staged whitespace checks pass.

Frozen translator SHA256:
`70DD98E2658FEFFAB820C92D1A415400F912884E1B28908C51CEBB65D60B81DA`;
walker:
`726B99640DC967997BD6312A501AEEB3B261206591364FDB18215435980B0514`;
harness:
`70258F24A33C5068AE24686D62128E24A4651A6BC78279A86023D54D1EE4AB66`.

The common typed value retains presence, numeric width and held references;
physical place selection is shared by address, dereference, element and PUT.
SET working-cache state is distinct from physical PUT. Explicit pointer
declarations reuse own rows; addressable inputs have callee-owned activation
storage. All primitive/native/mail/capture consumers use the actual callee
input/result contract, exact-width numerical cells and canonical `void*`
transport boxes. No-result calls no longer expose incidental body-last values.
Borrowed P0 value spans replace the touched synthetic span/token rescanning.
The paired L1/L2 ABI norm was synchronized in `c3ea28e` before this landing.

Mutation evidence is deliberately separated: **19 generated-C runtime
mechanism detections**, **nine assertion inversions causing 18 runtime
failures**, and **30 observer-only rejections**. Files are retained under
`portable_reference_typed_eval_mutants_20261001` and
`portable_reference_typed_eval_corrective_observers_20261001`. The initial
ADDRESS mutation survived; its artifact remains. Adding a non-null address
assertion made the same generated-C mutation fail with walked exit 82 while
the native control passed. Do not retroactively claim the original fixture
detected it. The owner-guard mutant independently fails its foreign-owner /
no-publication checks. Observer rejection is not executable proof.

Full01 remains preserved: **984/1052, 68 failures**, comprising old 52 plus
16 transient failures. Ten were precise generated-representation observers;
six were diagnostic expectations after earlier capture validation or real
own-pointer root resolution. Only the harness changed between full01 and
full02. Replacements retain admission, identity, payload/consumer linkage,
negative refusal causes and explicit native/walker controls; 24 targeted
observer mutants reject. The earlier 35 expanded diagnostic failures also
pass on the final frozen source. Neither set is silently labelled old debt.

Still open: source-site visibility/hidden-input selection; native-word
dispatch for static calls; general callable actual projection; Array-formal
and descriptor-follow paths; recursive Q58 head resolution; actual pointer
cell C99 aliasing; the existing 52 full-gate failures. No stable promotion,
List migration, self-build, §§8/8a or application completion is claimed.

<a id="reentry-publication-repair"></a>
### Re-entry publication and path calls: checkpoint 0c5dd61

The removed guard implemented an earlier Codex interpretation, not a primary
author exception. [The historical implementation record](working-state-7b.md)
§3 explicitly attributes "a re-entered activation publishes nothing" to Codex;
commit `cf7dd58b` and the fixture comments repeat that attribution. The author's
load/dirty request and the publication boundaries restored from origins 21.5
and 21.6 require the normal dirty write-back at calls and exits. Removing the
former fresh I2 graph does not authorize dropping the inner activation's writes.
The current [recursive trace](../docs/spec/LMX_semantics.en.md#activation-history)
therefore uses one S with separate working values and ordinary publication.

Native publication now uses ordinary dirty state. `l2_m_tracked`,
`l2_emit_act`, generated TLS counters and their entry/call updates are gone.
Walker `active_top`/`active_over` and frame `up/reent` support are also gone;
ordinary machine frames, scratch, working values and results remain.
`l2_path_current` resolves both method and named-Structure procedure roots
to actual native `self` or existing walker AT/PUT holder zero. Explicit paths
stay graph-direct; they do not read the working cache.

A real walked-root test then exposed a second dependency: graph CALL
discarded the selected path and called the static original method. The
shared path-headed call builder now supplies the existing resolved path
expression to existing EXEC child 2. That target is evaluated once and
ordinary dispatch uses its descriptor; static method metadata still supplies
signature/result/input contracts. No copy-only route or new opcode was added.

Deliberately migrated expectations: re-entry and peek twins give **293**, not
223; bare controls remain 23. Recursive local result 123 and final y 12 stay,
but the innermost published x is 0, not 3. The clean-return twins observe outer
working x 2 versus physical x 9 and preserve 9 after clean outer return.
The address test keeps real shared-cell identity and value 55 by clearing
pending dirty state at an ordinary checkpoint before the direct write; its
separate uncheckpointed control correctly republishes pending 0. Taking an
address itself does not clear dirty state or create a checkpoint.

Exact restored acceptance:

- `build/l2_harness/reentry_publication_20260930_final`: **192/192**, 189 fixtures.
- `build/l2src/reentry_publication_20260930_01`: **281/281**, 104 selftests.
- `build/l3/reentry_publication_20260930_01`: **11 suites, 295 checks, four inventories**.
- `build/l2_harness/reentry_publication_full_20260930_01`: **988/1040**, the
  same 52 failure identities as `74df17d`; all six new rows pass, no prior
  green regressions, fixed old failures, removals or duplicate fixture rows.

All 20 owned files match frozen source, 19 match full staged inputs and all
1037 actual fixture files match live sources; the existing intentional
missing-input row remains absent. Eleven generated-C mechanism mutants
compile/link and fail their intended runtime checks. Six separate assertion
inversions yield eight runtime failures and are restored. Two positive
instrumented artifacts independently record distinct descriptors alternating
A,R,A,R, with actual native words 1 in native calls and 0 in walked EXEC.
Merely setting `WalkMethods` did not prove the mode in earlier diagnostic
attempts; the final witnesses exercise the actual dispatcher.

Evidence directory: `build/l2_harness/reentry_publication_evidence_20260930`
(`release_report.json`, `final_owned_manifest.json`, `full_comparison.json`,
`full_fixture_manifest.json`, `runtime_gate_evidence.json`,
`mutation_summary.json`). Translator SHA256
`6A2FE54531B90C56CCA6145B023298BDC7940443FF44F08DF21923E50C8B76BC`;
walker `361D20B88AD7D2E809B9564006086DBA3A95438CD98575F8A93F0F32C030BBE3`;
header `7ED73828AC4C3B60F66D77D52BB42BED7B45B7F9BA5554F165950330281AACC1`.

This closes only the bounded repair. Source `R()`/bare R after a named-root
merge, external `A\M\hits`, omitted named primitive initialization and
general copied-parent/sibling identity remain recorded defects. The named
copy observer calls the actual captured merge result through the dispatcher
in explicitly forced walker mode; it does not prove native compilation of
that merged root or fix source R binding. The fn-copy witnesses cover actual
native and walked copies. Canonical-body/copy and portable references remain
open; stable is not promoted. Two stale comments near
`unit_fresh_instance_skipped_decl` are deferred to the next source slice,
not silently edited after these gates.

<a id="assignment-rhs-repair"></a>
## Shared assignment and reference-initializer repair

The source repair after `661735a`, committed as `6be1235`, is verified by the focused run
`build/l2_harness/assignment_rhs_20260930_final01`: **59/59 targets**,
comprising 56 fixtures and three infrastructure/scope targets. All twelve
previously green assignment regressions pass without weakening their
expectations, as do fifteen new witnesses and twenty-nine pointer, address,
CHAR, catch, merge and Array-element controls. Catch and root-merge twins
retain actual native and driver-cleared walker execution.

The full generated run `assignment_rhs_full_20260930_01` reports
**1003 targets: 949 OK, 54 FAIL**. Compared with the 988-target API-cleanup
baseline, sixteen old failures pass (all twelve assignment regressions plus
four existing admission rows), fifty-two old failures remain, all fifteen
new fixtures pass, and none is removed. Two previously green diagnostic rows
now fail: `unit_colon_graph_const_target_refused` expected pointer rebinding
to be a const write; `unit_colon_graph_update_admission_blocked` expected the
old unimplemented-admission refusal. Both now reach their unrelated invalid
valued root return. They were then replaced by actual runtime witnesses of
the accepted reference contract, not expectations for that root error.
This bounded fixture-only migration did not change production bytes.
`baseline_comparison.json` preserves all per-row outcomes; the complete suite
is still red, and these results are not a clean-kernel gate.

One `L2TypeContract` projection now supplies cast checking and emission.
Known L2 values, opaque raw-C results/atoms and unresolved L2 names remain
distinct. C function-pointer results without an L2 result contract remain
opaque C ABI values, not invented integers. Object-pointer compatibility
uses immediate pointed-to types and qualification: `void*` can convert to
an object pointer such as `char**`, but `void**` is not generic and
`char**` cannot silently become `const char**`. Pointee const does not make
the pointer binding itself immutable.

Reference declaration initializers and subsequent assignment use one
receiving-value check. Receiving-model admission survives machine conversion,
including `void*`, a compound opaque-C expression and a returned Structure
model. Emission evaluates the candidate once into a correctly rendered
receiving-type temporary, performs `implements`, then binds the destination.
An omitted reference initializer remains zero. Function-pointer calls in
expressions now publish pending values at the same checkpoint as other
external calls, before the helper dereferences a real declared cell.

Independent source/generated-code review covered the compound-admission
registration, quoted low-level pointer type, const-qualified temporary,
raw `c.*` atom and function-pointer checkpoint paths. Deliberate faults were
detected: four runtime assertion inversions; six pointer type/depth/const
compatibility failures; one removed function-pointer checkpoint; and four
runtime admission bypasses that retained the emitted `implements` call text.
Thus admission evidence is not merely a required-text pin. All mutants were
restored before the final focused gate. Frozen translator SHA256:
`AB8BE43D95FD42FF0D09505CC4652657373E5E44770C7CC4B6375F3B852A3777`.
The full run uses the same translator bytes. Its harness SHA256 is
`C59BB45CD9987EC4D87EA6B1CD043848F0FB2160FA0001378503EAB09B3D8EBA`;
`source_manifest.json` records the source and two test-helper identities.

The restored final `assignment_rhs_observers_20260930_final` passes **61/61
targets (58 fixtures)**, adding the two migrated rows to the previous focused
set. The const witness preserves referent qualification while rebinding the
pointer; the named-model witness catches refusal of an incompatible candidate
and verifies that the old Good descriptor and value survive. Neither test
assigns a made-up model to an untyped `@(Lmx)` formal. Their two deliberately
inverted identity assertions fail at runtime with 81/83 instead of 7, then
the original bytes were restored. Independent review and coordinator hashing
matched all twenty-one committed source/helper/fixture/harness paths.
Final harness SHA256:
`F4FADCDFE5C2653422FEE8662124466EE43FD8D1D0CAD10870E0C8FE6C43756E`.
The final directory contains `run_evidence.json` and `source_manifest.json`.
There was **no new full run after the two-fixture delta**: 951/1003 is not an
executed verdict. Kernel/L3 sources were unchanged; their preceding results
below are inherited evidence, not new runs of those suites.

This slice does not establish whole-Array descriptor-address identity:
the retained Array witnesses address elements, not the whole descriptor.
Nor does it close general C99 compound typing, all model-bearing local field
paths, callable-actual projection or canonical-body/copy debt. The raw-C helper
used by the new runtime witnesses is test-only and is included in staged
source evidence; no C-name registry or production helper was introduced.

<a id="api-cleanup-full-checkpoint"></a>
## Previous source checkpoint: API cleanup and full regression inventory

`dst_chars` is removed from all ten public copy/merge APIs, their twenty
declarations/definitions, two driver signatures, 61 calls/templates and ten
harness expectations. The unused `lmx_char_rebind_known` is removed too.
This is one API change, not a shim or a second copy algorithm. Independent
review confirmed unchanged copy-map behavior, mutable CHAR identity, literal
tables, the anti-intern witness, merge observers and failure propagation.

The exact source slice has these results:

- `build/l2src/dst_chars_cleanup_20260930_01`: 280/280, 104 selftests.
- `build/l3/dst_chars_cleanup_20260930_01`: 11 suites / 295 checks and four
  header inventories pass.
- `build/l2_harness/dst_chars_cleanup_focused_20260930_01`: 33/33.
- All ten obsolete API signatures fail C compilation specifically with
  `too many arguments`; the corresponding new-signature probe compiles.
- `build/l2_harness/dst_chars_cleanup_full_20260930_01`: **988 targets,
  920 OK, 68 FAIL**. Compared by fixture identity with `after_return_full`,
  35 old failures now pass, all 15 new fixtures pass, 56 old failures remain,
  and **12 formerly green fixtures regress**. No fixture was removed.

All twelve current fixtures translate with the old full-run binary, but fail
identically with the pre-API `diagnostic14_final` binary and this binary.
Thus they predate the API cleanup; they are not excused as stale expectations.
The newly shared machine-local assignment check exposes incomplete RHS type
classification: ten unknown-type refusals, `parser_text_heap` rejecting a
known `void*` result at a typed C-pointer destination, and
`unit_local_init_graph_ref_admit_refused` lacking its receiving-model admission
route. The pointer-cast examples fail before the subsequent C member access
or `sizeof` operation. Repair this common checking route before proceeding
to the callable-actual projection; do not bypass checking for machine locals,
add C-name knowledge, or erase const/reference-depth/Structure constraints.

The twelve rows are `parser_alloc_port`, `parser_text_heap`,
`unit_c_member_len`, `unit_c_member_twohop`, `unit_c_member_write`,
`unit_fnptr_call_args_forms`, `unit_indent_stack_field_index`,
`unit_local_init_graph_ref_admit_refused`, `unit_p0_with_include`,
`unit_p0_without_include`, `unit_raw_root_c_control_compound`, and
`unit_sizeof_type_frame`. Per-row results and controlled attribution are in
the full-run directory's `cleanup_result.json`, `baseline_comparison.json`,
`pre_api_regression_probe.json`, and `old_full_regression_probe.json`.

Frozen SHA256: translator
`0870A8F68B72BE22B61B40050155D16B0365DE79B4560411480E0E5553C3C92C`;
harness `78FE5E64CA530E90ADAF7F7E1B7DA1BB78B31868BE543970E1ADA9494655A257`;
driver `3ADC906743D67A671AD3193667A6D8DC44A82BC65119783CDF836E397DDDE089`.
The kernel directory's `final_source_hashes.json` records the 24 API-slice
files. Parent verification also matched all 114 modified/new sandbox source
files against staged evidence: 98 against the full generated run and 16
kernel selftests against the kernel run. Harness API changes were separately
reviewed and hashed. All processes are terminal and diff checks pass.

The source slice is committed and pushed as `661735a` (115 explicit source,
header, driver, fixture and harness paths). Its preceding documentation
checkpoint is `9c9c314`. Unrelated user work was excluded. This is a
reproducible development checkpoint with disclosed failures, not a
clean-kernel or stable promotion, and not completion of §8 or §8a. Earlier
WIP/run statements below are historical records of their named slices;
the current full result above supersedes earlier full-corpus counts.

## Resumed after Q56/Q57 documentation correction

The author has resumed implementation through §§8 and 8a after a separate
documentation checkpoint. The earlier research HOLD is withdrawn. Use the
current semantic book construction/dynamic chapters and next_core_tasks §3:
no implicit Model:fresh clone, no unknown-argument declaration fallback,
explicit reference binding with conversion before structural admission,
nonexecuting signatures, and Q57 as definition containing an empty named
Structure rather than an immediate or delayed call. Earlier typed-binding
and empty-reference experiments are not the accepted declaration contract.

The preserved worktree was fast-forwarded to 6538898 without discarding its
code WIP. That documentation checkpoint is on main and origin/main. Current
code has not passed one exact-byte full generated/kernel/L3 gate. The old
full harness s7b108 had 105 failures; those include obsolete root-only text
expectations and real defects, not permission to weaken the harness.

Fresh diagnostics after the documentation checkpoint:

| Run | Scope and result |
| --- | --- |
| `build/l2src/resume_q57_20260930_01` | Optional `-Strict` run: 280 targets, 136 failures, primarily warnings promoted to errors; not the standard runtime gate |
| `build/l2src/resume_q57_20260930_02` | Standard `build_l2src.ps1 -Run -KeepAll`: **280 targets, zero failures**; includes the corrected deep-holder witness |
| `build/l2_harness/resume_ref_20260930_01` | Focused signature run: 8 targets, one failure exposed inconsistent raw/encoded formal types |
| `build/l2_harness/resume_ref_20260930_02` | Focused signature run after normalization: **8 targets, zero failures**, including existing primitive/reference controls |
| `build/l2_harness/address_name_20260930_09` | Common Structure/reference-cell address acquisition: **15 targets, zero failures**; 12 fixtures including depth refusals and existing controls; two deliberately inverted positive witnesses fail |
| `build/l2src/mapped_cycles_20260930_01` | Standard kernel after mapped-cycle repair: **280 targets, zero failures**, 104 selftests; runtime implements 55 checks (25 new), table 59 checks, zero failures in both |
| `build/l2_harness/resumed_full_20260930_01` | Full frozen WIP diagnostic: **966 targets, 854 OK, 112 failed**; not a clean-kernel certificate |
| `build/l3/resumed_l3_20260930_01` | **11 runtime suites / 295 checks pass**; overall exit 1 because four header-inventory expectations still require 72 names instead of the measured 73 after adding the operation-local LmxImplementsFrame; capacity remains 128 names / 8192 bytes |
| `build/l2_harness/formal_address_20260930_final` | Corrected static formal-address slice: **13 targets, zero failures**, ten fixtures; all three deliberately inverted positive controls fail at execution, then are restored before this final run |
| `build/l3/formal_address_20260930_final` | **Full L3 gate exit 0**: 11 runtime suites / 295 checks; all four header inventories 73/128 names and 1043/8192 bytes. Updated only the expected count for LmxImplementsFrame, not the capacity |
| `build/l2src/runtime_checkpoint_20260930_01` | **278 targets, zero failures**, 104 selftests, on isolated main ca2f1cd without translator WIP or its new metadata header; implements 55/55 and table 59/59 |
| `build/l3/runtime_checkpoint_20260930_01` | Isolated ca2f1cd: **11 suites / 295 checks, exit 0**; four inventories 73/128 and 1043/8192. Full console, including inventory results: `build/l3/runtime_checkpoint_20260930_01.log` |
| `build/l2_harness/native_gate_migration_20260930_02` | Translator WIP only: **15 targets, zero failures**, twelve migrated native/graph witnesses; separate 60-check graph-observer audit includes 40 negative mutations and eight valid temporary-renumbering cases. Not a full harness gate |

The first kernel run predates the subsequent reference-translator edits. The
focused harness does not replace a full gate. The stopped audit run
`build/l2_harness/20260930_144410` has no verdict and is not evidence.

The first signature experiment used existing Model and Other, not the withdrawn
implicit `Model: fresh` construction. Its claim that signature synonymy also
proved a local rebinding policy was not justified and has been withdrawn.
The current witness proves only reference transmission and descriptor identity.
Native named-value address acquisition now
distinguishes an actual Structure descriptor from an explicit reference's
cell. Flat and Frame forms use the same classification; an extra reference
level is not erased. Translator blob for the focused green run:
acec2a68ed3402c73bd72a4065e9057e2631a7fc. This does not yet prove unified
field/index paths or interpreted portable references. The full generated
harness and L3 runner must be repeated.

Independent review found that the new `unit_address_formal_depth_refused`
expectation was wrong under L2 §18.2–18.3: a reference-transmitted nonprimitive
formal denotes its descriptor, not the machine parameter's address. The
15/15 result remains execution evidence, not proof of that expectation.
The corrected WIP uses a shared logical input category derived from existing
signature/callable metadata, not the backend pointer spelling. The final
13/13 run above proves descriptor identity for both Structure-formal spellings
and callable formals, retaining primitive cell-address and genuine explicit
body-reference depth controls. The wrong refusal fixture was replaced by
positive descriptor witnesses. `unit_ref_signature_synonyms` now tests
transmission/identity, not a new formal rebinding policy. Formal call/rebind
classification has not been changed by this address fix. Array formals and
dynamic-input category propagation remain implementation gaps; no guessed
fallback category was added and no interpreted-reference coverage is claimed.
Final translator SHA256:
C2A8D284160E459FDE3A251F79B5DA1E6BFFA80962941CE6BD264711F8564D4B;
Git blob aa03bb62d38c6b4cafdcba205706656133f33d6b. Code remains uncommitted
WIP in build/opus_wt, not a main/stable-source promotion. The last full
generated run predates this final address correction and remains red; no
clean-kernel, §8 or §8a completion is implied by the focused and L3 successes.

### Latest full generated diagnostic (before char-storage repair)

`build/l2_harness/after_return_full_20260930_01`: **973 targets,
882 OK, 91 FAIL**, exit 1. Compared by row identity with
`resumed_full_20260930_01`, 21 formerly failing rows now pass; no formerly
green row regresses and no new row fails. Eight new rows pass; the former
incorrect negative formal-address row was removed/replaced, so the total
grows by seven, not eight. The repaired rows cover the twelve native/graph
witnesses, eight diagnostic migrations and the restored root FOR graph.

Remaining failures group by their observed harness reason: 43 mismatched
diagnostics, 29 generated-text assertions, 12 former refusals now accepted,
six missing-L1 rows, one missing native-note assertion. These are categories
for investigation, not a claim that every failure is a stale test: the six
missing-L1 rows retain real admission/construction dependencies described
below; graph observers must not be weakened to hide missing operations.

The [43-row diagnostic inventory](generated-diagnostic-migration-20260930.md#scope-evidence)
now distinguishes 34 masking void-root returns from nine other refusals.
Its bounded implementation groups are 14 current-contract fixture repairs,
13 raw-C/string witnesses, ten withdrawn unknown-head assumptions and six
production/construction dependencies. In particular, the Message addressee
test exposes a pre-layout semantic type check incorrectly using walker-layout
metadata; changing its expected text would hide the defect.

Frozen source is translator blob `9d5fc38fed49153379a3718493cf0d2a5f6cc79e`,
SHA256 `7A4A380C00FB2F55750329C1CC32BDE6E85818696ACE26AD9C635860712A14D1`;
harness SHA256 `4BD1F5CAE3E9A43ECA89E728EB4DBC3AF5A12F4A429548BA8998B4B6EC07DF20`.
The source hashes still matched after the terminal verdict, before the next
writer started. Source editing/build ownership then passed to the bounded
CHAR-DECLARED-CELL-IDENTITY repair. This result is not a clean-kernel gate,
a source promotion to stable, or a §8/§8a completion claim.

<a id="char-declared-cell-identity-verified-wip"></a>
### CHAR declared-cell identity: verified WIP

Mutable CHAR declarations, captures, publication targets and result destinations
now use fresh typed arena cells and in-place stores. Immutable literals and
expression transport remain interned. Copy uses the ordinary source-address
map: different equal-valued cells stay different, repeated references stay
aliased. Explicit pointer-pointee sharing and retained profiles are unchanged.
The first fresh CHAR constructor initializes the existing first-chunk literal
table before taking a mutable cell from the same typed pool.

Final exact-byte gates, all under repository `build/`:

| Evidence directory | Terminal result |
| --- | --- |
| `l2src/char_identity_20260930_final2` | 280/280 targets; 104 executed selftests; copy 270, call destinations 14, catch 23 |
| `l3/char_identity_20260930_final2` | 11 suites, 295 runtime checks; all four inventories pass at 73 types |
| `l2_harness/char_identity_20260930_final3` | 19/19 targets, 16 fixtures |
| `l2src/char_identity_mutants_20260930_02` | Six intended mutation failures; scripts `run.ps1`, `run_publication.ps1`, `run_held.ps1` |

Old-byte `char_declared_old_20260930_03` compiled and ran both address witnesses
red, exit 81 instead of 7. Earlier `_01/_02` were preempted by declaration/type
refusals and are not storage-failure evidence. The six final mutants cover
interned declarations, value-based copy collapse, missing copy memo, mutation
of literal CHAR, publication rebinding, and a held-call result in stack scratch.
For the last case, a generated-C observer proves both returned results belong
to the owner arena's CHAR range; restoring the exact stack-spare branch fails
86 while that stack object is still alive. The ordinary d/e fixture only proves
copied result values; it does not alone prove returned-reference lifetime.

The first L3 `char_identity_20260930_final` had six link failures for missing
`lmx_chars_init`. The correction is the actual module dependency: value_owned
imports existing `lmx_chars.lm1`, not a per-suite linker workaround. Every final
gate above includes it. Eight changed implementation/header files match both
final kernel and harness staging; 227 directly mapped kernel inputs match.

Final SHA256:

```text
l2trans.lm1             C9E583C67D00A37319A441EB7227270BB825DF2907F9002A8E4E7DAFA1260D82
lmx_value_owned.lm1     C0A37ABB9CE8B920D35382EECBBCF2EAEB5FE1C5530BEE720A4F31A690957A86
lmx_walk.lm1            D11276E1CE2693E9E681A0C28B8C8425468C0B882FAFBBC0947363BED07C34D9
lmx_graph_copy_owned.lm1 7CA9BF29625DBE97F8F3E33DBA98EF766FF67C7A4004CA8D7DA715CB436C008F
tools/l2_harness.ps1    F6F3F34BD7B872103326982A481294D6ED70A2807E7DA5A4DAE51225BA368E7F
```

This is verified source WIP, not a published translator or clean-kernel gate.
The full generated corpus still needs a fresh delta. No generated walker
primitive-pointer or held-root walker coverage is claimed. Remove unused
`dst_chars` from five public copier APIs and five forwarding merge APIs together
with callers before clean-kernel; private threading is already gone. Correct
the remaining old field-rebinding introduction in `lmx_chars.lm1` in that cleanup.

<a id="catch-pointer-verified-wip"></a>
### Catch scope and pointer contracts: verified WIP

`build/l2_harness/catch_pointer_20260930_final2`: **47/47**, 44 selected
fixtures and three build/scope rows. Parent independently checked the terminal
summary, source hashes and clean diff. All writer commands ended before the
next source/build owner started. No production runtime or driver change in
this slice; the earlier CHAR kernel/L3 results remain separate evidence,
not a claim that the full generated corpus has passed.

Hosted catch declarations now use the ordinary eligibility and formal binding
paths. `l2_rw_catch_stmt` restores scope with common enter/leave; native scope
recognizes direct P0 Structure operands without a catch-name branch. Numeric
catch cells stay uncached. The original catch/break/continue witness gives 105;
new payload and repeat witnesses prove 3→7, 3/5→7/9 and restored outer formal
(final 20), with real walker execution and PAD aliasing its canonical cell.

Legacy pointer slots retain the type from `L2Declaration/contract` and emit
through `l2_pointer_decl_text`. Machine-local assignments use the common
checker and existing model metadata. Opaque raw-C results no longer masquerade
as integer literals; C checks their machine receiving type, while Structure
targets still execute runtime admission. Compatible/incompatible `c.memmove`
descriptor candidates and the old `entry_index`/`entry_strcmp` pass their
positive/negative expectations. Ordinary numeric zero bindings, nonzero
literals, wrong primitive pointer types, lost const and wrong depth refuse.

Three deliberate source mutants fail: lost catch scope restores the wrong
value (83 rather than 20); the old slot type refuses legal char* assignment;
removing the shared checker accepts int*←char*. Mutations were restored before
the final gate; evidence is in `catch_pointer_20260930_mutant`. The first
`catch_pointer_20260930_final` stopped on an L1 nested-body cutter syntax error
before building; it is not a successful gate. The final2 restart includes the
correction. All twelve new fixtures match its staged bytes.

```text
translator blob 3c3dc506b53c0feec78f375b6f85d261560a1503
translator SHA256 24ABDF253083192AC34DC0FEF9165FC4D1969FD45676EC9136B258174F23D0F5
harness blob 3403e78cf6be0ef22e933aba0f63416814f11f6b
harness SHA256 4474122C95A930B4E269C2EAC99A4C52FB97CED72D3BAFBFD3A00FEDD6AF0E5D
```

Still open: full canonical body/copy identity, explicit `once\catch\x` walker
path, direct initializer `@: char p @a`, and complete C99 integer constant
expressions/literal forms. The null witnesses cover `0`, `0U`, `(0)` and `-0`
using the existing literal decoder, not a new constant-folding engine. Two old
unregistered sources are not positive coverage: `unit_ptr_local_scope` still
has a valued void-root return and `unit_unsigned_ptr` lacks its int→size_t
receiver; `_04` records those independent diagnostics.

<a id="observer-migration-verified-boundary"></a>
### Graph observers: migrated, one production failure exposed

The safe 19 stale observer rows and two root-merge rows now check relations in
the executable graph. Eight fixtures have success 7 rather than a zero that
could also result from skipped execution; their negative checks remain.
`Get-WalkGraphFacts` uses executable statements, final effective writes and
opcode-directed operand/body traversal. A value stored inside LIT is not code;
allocation parenthood does not prove attachment. CALL/EXEC use their respective
runtime code-selection contracts. Void calls explicitly require no result;
valued calls still require their real result-cell reference.

Final evidence under `build/l2_harness/`:

- `observer_migration_20260930_final02`: **24 targets, one failure**;
  20 of 21 selected fixtures pass. `unit_root_merge_three_operands` remains red:
  native exits 3 at stale generated check 72; the real walker half exits 0
  after satisfying the expected language result 7. Do not turn this into an
  expected failure or weaken parity.
- `observer_consumers_20260930_01`: **14/14**, including eleven existing
  GraphCalls/PadAliases/WalkedMethods consumers.
- `observer_migration_20260930_04/observer_mutants.txt`: **15/15 observer
  checks** (four baseline checks, valid ordinal renaming, ten negative
  mutations). Detached/orphan, CALL-inside-LIT, commented attachment, late
  overwrite, code/receiver/result/argument edge, opcode and next-role changes
  are detected.

Harness SHA256 `B0586F5141D02F22E043BFDA00A29AB7CEC70147501E37612FDB1C38D75B10C5`.
Production translator remains blob `3c3dc506b53c0feec78f375b6f85d261560a1503`;
no production edits were part of observer migration. The reported executable
hash `601D350E…2196` is the pinned **L1 bootstrap translator**, not a freshly
self-built L2 executable. Parent verified terminal summaries/hashes and clean
diff before handing source/build ownership to the merge-emission repair.

The subsequent repair below removes the unconditional merge post-success self-tests and their
dead declaration-literal metadata, while preserving real merge failure,
admission and result binding. Nine existing result-check pins need actual
runtime identity/value observations. Reading live value 6 in the unchanged
root witness after removal is required; the static audit alone does not prove
the native merge result correct. Full generated and clean-kernel gates remain
pending.

<a id="merge-live-verified-wip"></a>
### Merge: live values, test-only result observations

The translator no longer emits unconditional post-success `merge result check
71…91`. Seven dead helpers and declaration-literal value metadata were removed
(bounded translator delta +10/-249 lines). Actual operand preparation,
construction, admission, status-to-throw handling and result binding remain.
Nine harness rows now obtain result facts from the test-only merge taps:
width, current value, copied storage, callable native/own identity and qualified
retention. Configured facts are counted; skipping a successful call does not
satisfy them. The taps observe generated native calls, not walker primitives
inside the independently compiled kernel closure.

Evidence under `build/l2_harness/`:

- `merge_live_20260930_03`: **17/17** (14 fixtures and build/scope targets).
- `merge_live_20260930_final`: **43/44**. The only failure is the existing
  `unit_a3_capture_direct_vs_copy` absolute `19U` pin versus emitted `45U`,
  already present in `after_return_full_20260930_01`. It remains pending
  observer migration, not an expected language refusal. The saved
  `observe_a3_runtime.ps1` independently compiled and ran its frozen generated
  C with the normal driver: **13 checks, expected result 7, exit 0**.
- Both unchanged root-merge witnesses pass native and actual driver-cleared
  root traversal. The second merge reads live 6 after the first result was
  changed; original operands retain their values.
- `unit_merge_live_source` changes size_t 1→9 and CHAR A→B before merging,
  then changes the copy and checks that the source is unchanged. Empty and
  nonempty Array descriptor/backing identities have separate tap observations;
  this is not a new mutable-array-before-merge witness. Existing kernel tests
  retain alias/cycle coverage.
- `_03/observer_mutants.ps1`: **8/8** deliberately wrong property expectations
  rejected. `merge_live_20260930_mutants`: **5/5** deliberately modified
  fixture/driver cases fail, including copied native-word/own-cell/backing
  corruption and inverted live-value assertions. The root assertion fails
  in both native and walker execution. All mutations were restored before
  the final gate.

Final exact bytes (parent rechecked hashes and terminal evidence):

```text
translator blob e19c599184993d79ff6c42e15619b39b08b12d33
translator SHA256 0D25E51BA38B077989168BA3202FB3F9A3DD2E2A45D30BC10D5B4F8C041B4C78
harness SHA256 44774037313B028B2C6B051944F06EB5D8D96CCD374FC0EA4F2FE5AEF6050238
driver SHA256 5A1182DBE4C2CB8A47C50A723C88608230DC0CDF2BD1005A7E8E0DBF7A846CA3
```

Translator, driver and three changed fixture files match the final staged
snapshot. Scoped diffcheck passes; no mutants or active build remained at
RELEASE. The next writer owns only the fourteen diagnostic fixtures and their
harness rows. Runtime API cleanup, the full generated gate, source publication
and clean-kernel acceptance remain outstanding.

### Bounded runtime checkpoint ca2f1cd

The independently verified runtime slice is separated from translator WIP:
`lmx_chars`, `lmx_value_owned` and its corrected accessor-contract header,
`lmx_graph_copy_owned`, `lmx_walk`,
`lmx_implements` and its header; the three affected runtime selftests;
`tools/l3_type_budget.py`. All nine kernel source/test files were rechecked
byte-for-byte against `mapped_cycles_20260930_01` before staging. The final
L3 run above uses the same executable runtime bytes; the corrected header
comment is included in both fresh isolated ca2f1cd gates above. The isolated
kernel count is 278 rather than the WIP's 280 because the translator-only
metadata header is absent; all 104 runtime selftests still run.
The changes remove the admission
depth-32 and holder-depth-256 cutoffs, retain mapped correspondences across
cycles, and separate C99 numeric char reading from intern-table byte indices.
This development checkpoint does not promote stable `l2src`, publish the
unfinished translator, or certify the full generated harness. Mixed C99
arithmetic and the representation repairs below remain open.

The twelve migrated generated tests remain with translator WIP, not in this
runtime commit. They replace obsolete root-only refusals/global temporary
ordinals with actual output, argument/result/receiver graph relationships,
and a non-null native root. In-memory mutants fail for the missing property;
renumbering temporary variables remains valid. The root FOR row was expressly
left red because it lacks the graph, despite its correct native result.

The full harness's 112 failures split initially into 37 generated-text
assertions, 51 diagnostic-text mismatches, 17 newly accepted former-refusal
rows, one missing expected note and six missing-L1 results. This is a failure
classification, not permission to rewrite expectations wholesale. Of the
51 diagnostic mismatches, 42 are preempted by a void-callable return-with-value
diagnostic. Read-only source review confirmed the root really has no result
and the common guard is correct; this is not permission to replace all 42
expectations. One is a genuine root-return negative, thirteen are raw-C/string
tests with invalid legacy tails, four put a range check in a void root, ten
involve unknown-head/withdrawn construction semantics, and fourteen require
purpose-specific repairs. Remove invalid test scaffolding while retaining
the original observation; do not weaken the common void-result guard.
Four no-L1 cases reach the real `graph assignment admission requires
receiving-expression tests` gap. The other two encounter static admission
failure and also contain withdrawn implicit-copy setup.

Even green old rows are not proof of current semantics: the `unit_bind_*`
family still includes executable `Model: b c` / `Model: fresh` construction.
Conversely, do not migrate by fixture name alone: the current
`unit_fresh_instance_skipped_decl` and `unit_recursive_fresh_instance` exercise
activation/reentry, not the withdrawn model constructor. Preserve their
behavioral purpose. The 1503-source frozen diagnostic aggregate is
cf124130a927ed68474da7462f3a904b45649509ee5aa015e965b122c8befa9f.

Mapped admission uses one operation-local traversal with pending/cached
correspondences for both providers. Back-edges retain those correspondences;
unvisited siblings still undergo admission, and failure does not publish a
cache entry. All 231 staged kernel source files match the live bytes in the
green runtime run. Aggregate staged-source SHA256:
5475b1c099ed630510914065122925ced8dad2888e5b840b8bd8d23dd774ac3d.

## Definition/body role clarification

[Q58](https://gitlab.com/michael0xf/lmx/-/blob/b5ba91964caae3f48d49cb65f5c9fad8e255e1f6/LMX_blog/q/q58.md) was answered on 2026-10-01. After a callable put
is defined, `Batch: (put: 7)` retains the ordinary application in its complete
structural body; the definition executes nothing. No separate saved-call
object, closure wrapper or data graph is created. Resolve each nested head
in its ordinary lexical/receiving context; neither tail emptiness, argument
count nor surface form changes that rule. Q57's empty nested makeA example
must not be generalized to redefine a known callable. Preserve the full
binary tree, comment text and the nonexecuting address-to-name information.
The ordinary native word selects compiled execution or walking; missing
native code alone is not evidence that the preserved L3 body cannot execute.
The current ABI gate continues before the bounded resolver implementation.

Read-only implementation recheck (2026-10-01), sandbox translator Git blob
`e0f7028a943b90d9d4bebab1c5221bf38745b4d6`:

- A root Batch with a known fn head already passes through `l2_ns_body_stmt`
  and the original body retained by `l2_ns_proc_add`; `l2_bind_node` binds
  the method. `unit_named_struct_exec_call` is a nearby native witness, not
  an exact Q58 native/walker proof and not part of expanded02's 228 targets.
- An unknown nested empty head is still missing from `l2_ns_decl_first` /
  `l2_take_ns_body`. Method-local definitions have a separate
  `l2_local_ns_shape` recognizer, and walker construction is refused.
  The method-only check in `l2_ns_body_stmt` is not general resolution of a
  known ordinary Structure head. Deleting the old `Model: fresh` recognizer
  alone will not close these gaps.
- `l2_ignored` / `l2_next_active` skip comment/disabled nodes; preservation
  of comment text in emitted metadata is not established. Do not claim it
  from the executable body tests.

After common known-head call classification, consume the same resolved role
recursively in root, named-body and method-body construction, checking and
both emissions. Witness exact Batch/put with no definition-time effect and
an attached application node; both-unknown C/makeA with an attached empty
child and no call; repeat in method-local and nested named contexts; retain
comments and diagnostic names without using either for dispatch. Native
and actual walked execution must be distinguished. Mutants must expose
known-head-to-definition, unknown-head-to-call, premature execution,
dropped/detached children, and role changes based on context or punctuation.

## Pending regression migrations and runtime defects

- Verified WIP negative-fixture batch: `entry_puts_after_return`,
  `unit_lit_range_arg_int_overflow`, `unit_s1_throws_entry_unhandled_refused`,
  `unit_bare_unknown_refused`, `unit_discard_unknown_refused`,
  `unit_callable_descriptor_direct_refused`, `unit_callable_formal_sig_refused`,
  `unit_colon_unknown_value_refused`. Only the first changes to the common
  void-callable diagnostic; the others discard the tested call/expression or
  remove the invalid valued root-return tail, retaining their own intended
  rejection. `native_diagnostics_20260930_final` passed 11/11 targets; eight
  valid counterparts in `native_diagnostics_20260930_mutants_03` passed the
  same frozen L2 → L1 → C syntax/constraint pipeline. All eight negative
  fixtures were restored exactly; 128 staged L2 source files match live bytes.
  Translator SHA256 remains
  `691E7F9D74DEDB3AF26F91FFC214DDF6730AAA5ED32FD256375EF588E5BD2F0B`;
  harness SHA256 at this gate is
  `9EFC527FA99EA015E487A68A24E58E5473327FAC7C22A46924BB2AACB667FC07`.
  This is diagnostic specificity, not runtime acceptance of the positive
  counterparts. The first catch-based positive attempt exposed separate
  RETURN-ABI-EMPTY-HANDLER defects, recorded in defects.md; the final
  unhandled-throw counterpart removes the callee's throw instead of asserting
  catch correctness. Those generator defects were repaired in the next slice
  below, independently of the negative-fixture migration.

### Void return ABI and empty generated bodies

`build/l2_harness/return_abi_empty_20260930_final2` is GREEN 27/27:
24 fixtures plus build/scope rows; all 142 staged inputs and all fixture bytes
match live. It includes the eight diagnostic rows and four root-hosted controls.
The three new fixtures cover ordinary and status-ABI exits, publication,
fallthrough, real throw/handler effects and empty or pure-discard bodies.
They require `-Werror=return-type`, native attachment and native/walk-root
execution; the plain sub witness also executes with method natives cleared.

`l2_emit_empty_return` chooses the resolved ABI success return. Empty output
ranges are materialized as an L1 empty Structure only when the generated
control/handler scope needs a body. A native prelude already contains code;
putting an extra `()` after its declaration instead triggers L1 repeated-
declaration inheritance. The output-layout requirement is not source syntax
or an E-specific language rule.

Both old-emitter mutants fail the intended C/L1 constraints. Removing the
early return or the actual throw gives exact exit 81 instead of 7 in both
modes; requiring 81 in a control row then passes. Reproduction and logs:
`return_abi_empty_20260930_runtime_mutants/run.ps1` and sibling mutant runs.
Final translator SHA256
`7A4A380C00FB2F55750329C1CC32BDE6E85818696ACE26AD9C635860712A14D1`,
blob `9d5fc38fed49153379a3718493cf0d2a5f6cc79e`; harness SHA256
`4BD1F5CAE3E9A43ECA89E728EB4DBC3AF5A12F4A429548BA8998B4B6EC07DF20`.

The earlier expanded run was 27/28: `unit_s1_catch_user_break` repeats the
pre-existing missing-text assertion from `resumed_full_20260930_01:244`.
That row was not relaxed; the final bounded run excludes this unrelated
text-observer debt. Empty `sub` trailer attachment is also still OPEN in
defects.md; the final tests do not claim to exercise that parser behavior.
The new full generated diagnostic `after_return_full_20260930_01` has the
terminal result recorded above; it remains red for the remaining dependencies.

### Remaining regression migration

- Frozen audit of the 29 generated-text failures distinguishes real graph
  omissions from names that merely shifted. `unit_root_merge_three_operands`
  and `unit_root_merge_body` each contain both ordinary native merge calls
  and two retained PUT_REF(PRIM_PUB(`lmx_walk_merge_map`)) sites. Their
  `l2_mops` is a native activation-local operands array, not a forbidden
  permanent data graph; old Absents came from interpreter-only entry
  lowering. Replace those Absents with relation-aware native/walker merge
  site/order/result/identity checks, not a ban on ordinary native scratch.
- `unit_s1_catch_user_break` instead has no retained operator graph at all:
  shared walkability classification rejects supported catch-parameter
  storage. See CATCH-FORMAL-RETAINED-GRAPH in defects.md; preserve its
  failing graph observation until the common path is repaired. This is an
  independent prerequisite, not a reason to wait for canonical-body merging:
  numeric catch fields already use the same PAD/canonical cells, and the
  common cache policy already makes them direct OF/PUT_OF accesses. Remove
  the eligibility exclusion and restore catch scope with the existing
  enter/leave mechanism; require native/actual-walker payload mutation,
  repeated delivery and scope-restoration witnesses. Graph-copy identity
  is still a separate dependency.
- `unit_make_adder` needs a captured-cell identity witness: an ARG/OF/NODE
  graph and a correct numeric result alone cannot replace its former AT
  claim. Tie this to the capture/copy repair rather than substituting one
  observed opcode for another.
- Six other rows still use withdrawn implicit-copy setup: `unit_a3_capture_direct_vs_copy`,
  `unit_walk_struct_formal`, `unit_root_model_field`,
  `unit_colon_method_lexical_model`, `unit_field_path_unit_colon`,
  `unit_matrix_callable_struct_identity`. Migrate setup to explicit merge
  while retaining their capture, snapshot, formal and path invariants;
  coordinate with settled head resolution, not a mass expected-output edit.
  The pending source changes are exact: replace `Model: left` with
  `left: merge Model` in the A3 row; replace both `Model: left` and
  `Model: right` likewise in the walked-formal row; replace `Model: m` and
  `Model: n` in the root snapshot row; and replace respectively
  `Model: fresh_branch_xyz`, `Model: fresh` and `Model: m` in the lexical,
  field-path and callable-matrix rows. Keep the existing nonzero 7/15/7
  results for A3/root/formal. The lexical and field-path rows must additionally
  mutate and read the merged local while proving named `Model` unchanged, and
  the matrix row must still prove that all three calls mutate one `m`; give
  all three an unmistakable nonzero success result. Run the A3 native and
  existing `WalkMethods` twin; the formal row is actual-walker method evidence.
  The other four rows remain native evidence unless a deliberate walker twin
  is added. The earlier A3 direct-runtime checks are useful evidence, but are
  not acceptance of these unrun rewritten fixtures or of their new graph
  shapes.
- Extend the existing `Get-WalkGraphFacts`/`GraphShapes` observer for those
  rows; do not add another generated-L1 parser. Resolve each frame owner
  through the existing alias map and allow an owner tag to tie a method-body
  shape to the exact callable descriptor used by a reachable `CALL`. Edge
  tags must compare semantic occurrences, not `l2_rwN`: an `OWN` occurrence
  is its resolved owner plus own index, an `ARG` is its resolved method owner
  plus formal index, and `OF` is its holder occurrence plus field index.
  This is sufficient to require: A3 direct calls use `left` while the returned
  node uses a distinct captured copy; peek/poke/sum use ARG indices 0/0/(0,1)
  and field zero and their calls receive the exact left/right occurrences;
  the two root merges publish distinct snapshots around the named-Model write;
  lexical and field-path PUT/OF operations address their merged local; and all
  three matrix calls pass the same `m` to bump's PUT_OF(ARG 0, field 0).
  Every match must remain reachable from the executable sequence. Mutants must
  accept arbitrary temporary renumbering, but reject an orphan matching frame,
  a detached edge, changed opcode/width/ARG or field index, a swapped callee,
  and replacement of a same-occurrence actual by a fresh merge. Runtime
  mutants must also reject skipped calls/writes/merges, aliased root snapshots,
  escaped A3 returned-copy writes and a missing or incorrect success marker.
- Nineteen text-observer rows have matching operators/roles/typed inputs
  under different temporary or slot identifiers. Replace literal `l2_rwN`
  and slot pins with opcode/arity/edge relationships plus their runtime
  results. Require attachment to the tested executable sequence, not merely
  the presence of an orphan frame. The legacy `unit_walk_inputs`,
  `unit_walk_recursion`, `unit_walk_loop`, `unit_walk_trailer` and
  `unit_walk_mixed` still use success exit 0: their migration must also change
  the success witness to a nonzero result/explicit marker while preserving
  failure branches, so a skipped body cannot pass. This extends the necessary
  scope beyond harness text alone. The make-adder native-note exists, but its reason changed;
  assert a stable located boundary plus the actual native word, not the
  transient mixed-arithmetic refusal as a language requirement.
- Raw-C bad argument/arity/nested-call fixtures must not run. Preserve their
  emitted C and verify its constraint diagnostic with the target compiler
  (`-fsyntax-only -Werror=int-conversion`), not name-specific L2 validation.
  Current generic `toolchain-refuses` flags can leave an object after an
  integer-to-pointer warning, so they do not yet prove this property.
- `unit_discard_calls` needs explicit `node\hits` writes and graph observation
  to prove discarded-call side effects. Bare hidden-input writes correctly do
  not update the root; do not change language semantics to satisfy its old
  expected number. `unit_addr_slot_structure_projection` still demands obsolete
  `Lmx**` semantics and is not eligible for a mechanical success flip.
- `unit_value_call_sub_refused` asserts an obsolete no-result-callable argument
  policy. Current semantics passes that occurrence by reference; receiving an
  int still requires compatible conversion/admission. Do not retain the blanket
  value-call rejection as proof of the current argument rule.

- Remove the old callable-versus-reference distinction in
  `unit_value_formal_call_refused`; `(Model: v)` and `(@: Model v)` are
  reference-transport synonyms in signatures only.
- Migrate executable implicit-copy setup `Model: fresh` to explicit
  `fresh: merge Model`, retaining copy independence and per-activation tests.
  Do not mechanically change the identical spelling inside signatures.
- Old `A: b c` alias/admission fixtures must use explicit `@: A b c`, not
  merge: a copy would destroy the identity property those fixtures test.
  Keep known-head calls with unknown arguments as call errors, not fallback
  declarations. Add Q57 graph-and-effect witnesses at multiple positions.
- Mapped-cycle admission is published at the intermediate runtime checkpoint
  `ca2f1cd` and gated above; it is not a clean-kernel checkpoint. Preserve the positive and negative
  cycle/sibling/cache witnesses when integrating the remaining translator work.
- Built-in mixed machine arithmetic must follow target C99 promotions and
  operations. The walker still rejects some different promoted types. Fix
  common operand typing separately from receiving-place conversion/admission;
  do not silently use host widths or the Message conversion table as an
  arithmetic operator dispatcher. Native/interpreted parity is required.

## Acceptance

§8 requires maintained L3/L2 sources for runtime, parser, both translators,
build/test/finalize tooling. Generated L1 is allowed before C. Bootstrap once
from tracked generated C; build, test and replace the binary; repeat with the
successor. Two actual successful generations, no handwritten L1 dependency,
historical binary fallback or PowerShell/Python stage in the accepted cycle.
The old run_self_build 8/8 is only a handwritten-L1 fixed point.

§8a follows §8: post through ordinary call/admission/result semantics over the
same mailbox. T01–T26; one ask to three routes = 1 execution/1 reply/3 deliveries;
three asks to three routes = 3/3/9. No second queue, resolver or graph.

## Current repairs and evidence

- E now has the ordinary void native body/trampoline/native word.
- Native compilation does not erase the executable graph. Supported E bodies
  use l2_rw_methods_count/emit, l2_occ_expr and l2_m_width. No separate E loop.
- Send metadata is keyed by owner and source statement. Graph/native emission
  use one l2_msend helper; the root-only registry/counters were removed.
- Callable-result initializers use l2_check_call, restoring D105 admission maps.
- Typed own-reference binding uses admission, as locals/formals do. Letter
  payload extraction follows grouping and explicit reference expressions.
- Dynamic calls and named-Structure hidden inputs share typed arena-cell
  materialization. A stack pointer is not a typed address for the walker.
- Literal/dynamic size_t array indices share native load/store emission.
- The implemented-body predicate includes callable-result constructors whose
  return is attached to the result-signature Frame.

Focused evidence under build/l2_harness:

| Run | Result |
| --- | --- |
| s7b102 | 9 fixtures; reference admission still failed |
| s7b103 | 7 reference/capture fixtures passed; 10 targets including infrastructure |
| s7b104 | 5 of 6 fixtures passed; held char remained |
| s7b105 | Unknown focused-fixture name rejected; no fixture evidence |
| s7b106 | 9 graph/native/reference/capture fixtures passed; 12 targets |
| s7b107 | Dynamic index and T7 constructor passed; held char exposes Q55 |
| s7b108 | Full harness: 959 targets, 105 failed; stale root-only expectations and genuine remaining gaps must be separated |
| s7b110 | 6 focused fixtures, 9 targets passed: C99 char capture/results and range checks, signed int/size_t controls |
| s7b112 | 4 focused fixtures, 7 targets passed: char callable formal, dynamic index, two L2 OOB translation-only witnesses |
| s7b113 | Full Windows runtime kernel gate: 278 targets, 103 self-tests, no failures |
| s7b114 | Full L3 runner: 11 suites and 4-unit type budget passed |

OnlyFixture is labelled diagnostic scope and cannot certify a full gate.
The full generated/kernel/L3/docs/diff gates remain mandatory.

Changed expectations: unit_next_message_loop expects 5 by answered Q53 (inner
receiver declares another m); unit_throwing_callable expects 1,1,2 by Q44
(merge copies mutable occurrence/state, shares only the native implementation).
The s7b101 null-instance experiment was an overbroad declaration skip through
l2_root_ref_row, not proof that Model:m construction itself was broken.

## Remaining clean-kernel dependencies

### C99 primitive meaning and Array indexing (Q55 answered)

The author requires C99 target types, including plain char signedness. Remove
unsigned numeric reads of char, but retain byte-index normalization for the
intern table. Check native/walker arithmetic, admission and captured results.
Array length comes from its descriptor. L2 performs no bounds checks. L3
checks only the final flattened index against total length, not each axis;
do not add runtime dimension lengths to the base descriptor. A rectangular
Array and an Array of Arrays remain distinct. See LMX_blog/q/q55.md.

Initial Q55 WIP witness: q55_char_kernel_s2 compiles the kernel and links
lmx_walk_lt_signed_selftest; direct execution of its Windows .exe passes
268 checks, 0 failures, 0 construction errors. The Python diagnostic runner
reports a missing extensionless output even though GCC creates .exe; its
aggregate verdict is NOT a green gate. The standalone older run_walk_selftest
runner lacks lmx_call linkage and is also not a green gate. Required Windows
kernel/generated/L3 gates remain pending. Numeric getter, cross-arena intern
copy and char arithmetic promotion are tested; full conversion/call coverage
and profile range admission remain work, not a completed Q55 checklist.

Read-only source audit: length already reads the descriptor. Walker ELEM and
ELEMPUT check the final index. Native lowering currently loses the source
operation's L2/L3 level and always emits unchecked access; the test knob is
not a language-level selector. Retain the actual level before adding native
L3 checks. Rectangular flattening is absent; two nested ELEM nodes currently
mean two separate Array descriptors. l2_array_literal and l2_arr_operand also
reject static OOB indices in L2. Translation-only witnesses must not execute
undefined C accesses. Do not remove Structure-slot validation as an Array fix.

### General receiver composition (Q56)

The author's clarification supersedes the proposed Array-specific residual-type
scanner. Ordinary nested receiving expressions must share one resolution path;
`[]: []:` is not a special grammar or another Array kind. Replace the existing
shape recognizers, not just their depth limit. `length` consumes the ordinary
resolved operand. The author settled sequential paths as `a[i]\[j]\[k]`,
distinct from flat C-like `a[i][j][k]`; do not recover or infer rectangular
shape. Detailed code boundaries and
acceptance: [general receiver resolution](receiver-resolution-20260930.md).

<a id="native-call-dispatch"></a>
### Select every call by the actual occurrence's native word

**Released source checkpoint `621e8af7bd9e14b8c80951d880dfa77ab68c5e82`.** The final frozen
translator is `6F3F4EC9D04A281FDDAF28C1438981AB48F29C32B773AD3704880BA02D962640`;
the owned set has 44 paths. All ordinary call selectors now enter the
selected occurrence through `lmx_call_prim`; the selected adapter retains
the direct typed-body call. Exact automatic transport replaces per-call
arena boxes. The removed numeric-only callable-formal restriction is
covered by an executed pointer-formal test, retaining its historical ID
`unit_cf_call_pointer_refused` and checking pointee values 41 then 73.

The shared stop repair checks the existing Message escape condition before
an adapter stores a result and before the caller consumes it or evaluates
the next actual. Walker propagates internal `STOPPED = -4`, publishes dirty
working values and rewinds scratch, then normalizes only at the public
boundary to success with no result. Array extraction preserves the status;
catch handling does not treat stop as a throw. No new graph, result value
or persistent state is introduced. This does not close the separate
[nonthrowing C-aggregate completion ABI](defects.md#nonthrow-aggregate-stop-abi)
or [C-value member projection](defects.md#foreign-value-member-projection).

Final kernel03 (`build/l2src/uniform_dispatch_kernel_20261001_03`) is
**286/286, 106 executed selftests**. Its standalone stop witness runs 37
checks across CALL/ADD, PRIM, LENGTH and ELEM, including actual Thread stop,
publication, unchanged receiving storage and scratch restoration. All 44
owned live hashes and all 33 kernel-staged owned inputs match the manifest.
Final focus01 (`build/l2_harness/uniform_dispatch_final_focus_20261001_01`)
is **35/35**: stop 47 native/48 caller-walk, ordinary dispatch 41, throw 40,
pointer-formal 13, foreign and Pair 13 native/17 root-walk. The foreign
bodies stay native. Fresh L3 runs have **11 suites / 295 checks**; their 990
staged L2-source comparisons and 55 scoped runtime comparisons match.
Full02 (`build/l2_harness/uniform_dispatch_full_20261001_02`) completes
**1052/1100, 48 FAIL**. Exact-ID comparison against released SITE full03
retains all 48 old failures; five added rows are green; there are no new
regressions, fixes, removals or duplicates. Against pre-stop full01, the
pointer-formal row is green again under its executed positive contract,
and the added stop row is green. This is not a clean-kernel checkpoint;
the 48 outstanding failures still block self-build.

Kernel01/02 were intermediate red setup runs, not runtime regressions:
kernel01 had 26 incomplete standalone link closures plus one new fixture
translation error; kernel02 retained the 26 link failures. The final 26
test entries add the real Thread and Schedule implementations through
existing source deduplication, not poll stubs or linker suppression. All 26
were independently translated, compiled, linked and executed successfully
with exact live hashes before the fresh kernel03 run. Those earlier
artifacts remain unchanged.

Mechanism mutation group01 (`uniform_dispatch_mechanism_mutants_20261001_01`)
has 12 runtime mutant cases / 14 qualifying executions and four controls /
five executions. The two aggregate mutations run in both native-root and
walked-root modes; the foreign bodies remain native. One additional
foreign-pointer ABI mutant is a compile-constraint check, not runtime
evidence. Observer group04 has 17 relationship rejections on final generated
L1; eleven are single-match and six deliberately change grouped equivalent
occurrences. These are observer-only checks, not compiler/runtime detections.
All original/changed artifact hashes in these groups were independently
verified. The stop/kernel mutation reconciliation is recorded below.

Stop mutation group01 has four cases / five runtime executions: four
completed assertion-failure runs and one detected runtime invariant failure
(`walk_call_stop_lost`, exit 3, `walk error: INVALID`). Its unchanged control
runs in both caller modes. Kernel mutation group01 has five cases / five
completed assertion-failure runs, each still reaching all 37 checks; its
control is 37/0. They separately test Array status, PRIM status, publication,
scratch rewind and public normalization. These mutants compile/link
successfully and change mechanisms, not assertions. Original/changed
hashes and actual failure logs were independently checked. The combined
record has 45 entries including controls and observer-only cases; this is
not 45 runtime mutant detections.

The release's `final_verification.json`, `baseline_comparison.json`,
`mutant_verification.json` and `release_checkpoint.json` are under full02.
The exact 44 committed blobs match the gated set; independent checks cover
122 staged owned copies, 176 gate-start hashes, 1195 staged LM2 inputs and
55 scoped L3 records, with no mismatches. The eleven L3 suites separately
have 990 exact staged L2-source comparisons. The persisted budget log
`build/l3_interp/uniform_dispatch_budget_20261001_01.log` records four
GREEN checks, using 74/128 names and 1056/8192 bytes. Both independent
reviewers approved the bounded release. Staged docs and whitespace checks
passed. No claim here closes the remaining 48 failures or §§8–8a.

**Historical preparation and intermediate evidence.**

Read-only preparation after the typed argument-transport slice:
`l2_emit_call` already selects the physical occurrence, evaluates/converts
actuals, admits them, resolves hidden inputs and publishes. Yet only the
callable-formal selector uses `l2_emit_call_ref` and
`l2_emit_dyn_call` / `l2_emit_dyn_tail` to enter `lmx_call_prim`. Unit/path
selectors instead reject a missing compile-time native body and emit a direct
`l2_mN` call, ignoring the selected occurrence's `native` word. The historical
plan paragraph describing direct native-to-native calls is not permission
to preserve this bypass.

Frozen `_16` formal-test C demonstrates the boundary: its native root directly
calls the three typed bodies while their descriptor words are empty under
`--walk-methods`; walking the root follows those empty words. These are real
native and walked body checks, but not proof that every call selects execution
from its actual occurrence.

Route all selectors through the already shared typed value-storage transport
and dynamic call entry after the common pre-call work. Remove the by-symbol
branch and the compile-time-native rejection. Preserve evaluation once,
selected occurrence identity, D-105 admission, hidden inputs, publication,
cleanup and thrown-result mapping, including implicit conversion edges. A
foreign by-value machine input needs its exact typed temporary from the
existing foreign-value emitter and that temporary's address, not a new direct
call fallback. This concerns explicit machine ABI values, not by-value LMX
Structures. Do not add an entry-name fast path or infer signatures at runtime.

Released-source preflight (`71c4743`) found two additional dependencies:
the old selector-2 loop in `l2_emit_call` admits only
`l2_prim_code_name` inputs, excluding otherwise supported pointer transport;
replace that gate with the resolved transport contract, not another whitelist.
Its early return also always uses `l2_emit_propagate`, whereas the later
static branch maps a throwing conversion edge (`edge != 0`) to the caller's
implicit `convert` throw. Factor common post-call status handling after the
shared dispatch, preserving that distinction. Merely routing static calls
into the old selector-2 branch would change conversion failure semantics.
Include a throwing-conversion witness, ordinary throw control and pointer
actuals in the dispatch acceptance set.

Do not confuse a missing native word with a descriptor-only contract that
has no executable body: retain the checker property exercised by
`unit_callable_descriptor_direct_refused`. Exact foreign-result storage also
needs inspection before expanding use of its adapter: the current throwing
signature and temporary use `Lmx**` / `Lmx*` for every foreign return code,
while a nonthrowing foreign by-value return has an exact typed destination.
Prove the supported pointer result with its actual declared C type; do not
claim throwing foreign aggregates or their interpretation work merely
because the ordinary dispatcher now accepts their call site.

The rebaseline audit also found per-call arena allocation in
`l2_emit_call_ref`: numeric inputs allocate persistent primitive cells and
char inputs use the interner. Before expanding this path to all selectors,
replace those transport cells with exact typed machine temporaries whose
addresses remain live through the synchronous call. Char transport is a
char cell, not an int box. Retain canonical void-pointer boxes for pointer
payloads. This follows the existing ABI: `lmx_call_prim` forwards storage,
the native adapter uses declared-width getters, and walker `value_load` /
`arg_place` copy from declared-type storage into the callee's own input cell.
Walker actuals already use scratch member addresses. Capture and mail copy
the payload into their own persistent cells; they do not retain transport
addresses. No supported scalar consumer requires arena provenance here.
This does not implement arbitrary foreign by-value execution in the walker.
Add a witness that repeated scalar calls do not grow arena storage solely
for transport; preserve scalar width, char bytes, and formal-address lifetime.
Measure occupied cells with the existing pool count, not merely the number
of ranges: allocating inside an already reserved pool may add no range.
The unregistered `unit_byvalue_foreign` has an obsolete valued root tail;
it is only a spelling reference until replaced by a valid nonzero witness.
Named-Structure and held-call sites already use this transport helper and
must also be included in its focused regression set.

The trampoline's internal call to its selected typed body is intentional;
routing that back to the dispatcher would recurse. Separately,
`l2_emit_library_wrappers` still calls a generated body directly and has the
already recorded unit-ownership/lifetime defect. Close that route with the
[owner-supplied library construction](#proposed-owner-supplied-library-construction)
under §8, without a singleton fallback.

Acceptance: retain a native caller; through the test driver's existing builder
seam only, replace one callee occurrence's native word with a compatible probe
returning a distinct result, and leave another callee's word empty. Observe
explicit and hidden arguments, one evaluation of an effectful actual, both
results and nonzero success. A direct-symbol mutant must fail independently
of a mutant breaking native-null walker dispatch. Preserve admission,
pre-call publication, throwing conversion and pointer/formal controls. This
is the next bounded dispatch repair, not an expansion of the current ABI
writer's active source slice; Q58's later answer does not merge these implementation tasks.

**Implementation in progress, not a release (2026-10-01).** The dedicated
`unit_uniform_dispatch` test tap preserves a native root/caller, replaces
the selected `Holder\target` occurrence with a distinct copy carrying a
counted typed probe, and leaves the original native word intact. A second
callee keeps its graph, loses its native word, and has its retained return
literal changed from 37 to 73. The source evaluates both routes before
reporting independent error bits. Released-source baseline retest returns83
and never reaches the counted native probe; the original first probe had
returned81 before reaching the second check. Those are distinct recorded
measurements, not interchangeable evidence.

`build/l2_harness/uniform_dispatch_probe_20261001_02` passes 12/12 targets
(nine fixtures). Its translator hash is
`757E0D3460787444049B1B1AF7B377DA434DD4496EC2AB536433617B276C999C`.
The dedicated fixture passes41 driver checks: three copied-occurrence probe
calls, exact scalar/char/pointer/hidden inputs, effectful-actual count,
unchanged occupied pool cells between calls2/3, and actual walked result73
under the native caller. Pointer/descriptor trampoline twins, held results
and conversion/ordinary-throw controls also pass. This is focused evidence,
not full-corpus acceptance. Probe03's ten old direct-C text pins await the
migration below; its additional foreign-value fixture first failed because
of a missing colon in the formal declaration, before emission. No foreign
runtime claim follows from that failed fixture. The subsequent measurements
below supersede that intermediate acceptance boundary, not its history.

**Pre-stop full-corpus snapshot.** Focus02
(`build/l2_harness/uniform_dispatch_focus_20261001_02`) passes **33/33**.
The ordinary copied-native probe has41 checks; its throwing counterpart
has40 and deliberately supplies result999 together with status1/payload91.
Three catches total273 while preserving receiving values11/22/33. Exact
foreign pointer depth, qualifiers and typed-null returns pass. A C99 Pair
value crosses typed argument/result storage through ordinary C helpers:
the received copy changes to99, the source remains41. Both foreign fixtures
pass native13/root-walk17 checks; their foreign bodies remain native.
This does not verify C-aggregate member lowering or nonthrowing aggregate
stop completion. The unread `l2_msg` private parameter and the dead t7
dynamic-call tracking/cap were removed with their complete consumer closure.

Full01 (`build/l2_harness/uniform_dispatch_full_20261001_01`) finishes
**1050/1099, 49 FAIL**, with twelve owned paths in its start manifest.
Frozen translator SHA256:
`0EE039AF513F0268D2516FC7CA0D6A18A928559159AA38B33570FD3E9EE81988`.
Two independent exact-ID comparisons against SITE full03 confirm four added
rows, all green; all48 old failures retained; no removed or duplicate rows.
The sole formerly green row is `unit_cf_call_pointer_refused`: it now
translates, whereas the old test demanded the deliberately removed numeric-only
callable-formal allowlist. Its body never called `applyP`. Replace that
obsolete refusal with an executed real-pointee pointer-formal witness and
retain genuine depth/const/signature negatives; do not restore the allowlist.
The full-run harness adds three exact transport-width observations after
focus02; source and harness evidence must not be conflated.

This remains an intermediate snapshot. Review found
[stopped-call result consumption](defects.md#stopped-call-result-consumption)
at native and walker boundaries. The real-stop witness and repair follow
full01 without changing its frozen inputs. Fresh final gates and the
independent mutation set remain required before release; none of this
closes clean-kernel or self-build.

**Observer migration and retained requirements.** The SITE harness had exactly
ten rows pinning direct `l2_mN(l2_c...)` call text. Focus02 replaces them with
method-scoped selected-occurrence, ordered typed-storage and result/status
relationships, retaining runtime, stdout, graph and admission checks. The
table records the properties, not permission to weaken a formerly unique
assertion or count an unexecuted helper as runtime evidence.

| Fixture | Property to preserve during dispatch migration |
| --- | --- |
| `unit_s2_vis_dynamic` | Hidden n comes from the caller's visible 7, not unit 3 or later 5; select the intended occurrence and typed input storage. |
| `unit_merge_in_method` | Distinct throwing/nonthrowing contracts, live merge, graph-call contract and result/status propagation. |
| `unit_recursion` | Direct/path recursion and throwing merge recursion retain results 3/4/2, selected self and exact size_t transport. |
| `unit_s1_return_callable_throw_abi` | Evaluating the bare callable tail returns 5; status remains separate from the value. |
| `unit_arg_addr_sticky`, `unit_arg_addr_dyn_types` | Preserve exact output and actual address before/after declaration; canonical pointer boxes carry those addresses, not another box's address. No sticky flags. |
| `unit_struct_decl_opp_call` | The formerly unexecuted probe now runs, requires `probe() == 2` and returns nonzero success7. Its selected add occurrence and literal1 remain observed. |
| `unit_colon_method_dynamic_precedence` | This is legacy `Model: fresh` setup with an unexecuted forward helper. Preserve a bounded regression observer, but do not count it as dispatch/hidden-precedence runtime proof; known-head cleanup is separate. |
| `unit_occ_sticky_selector`, `unit_occ_snapshot_selector` | Keep complete stdout and actual `between\bt == 2` / `after_last\al == 9` checks; trace the exact addressed cell through the pointer box and refs. |

Keep the `unit_root_call_wide` / `unit_method_sig_distinct` calls inside
trampolines: these select the already chosen typed body, not a dispatcher
bypass. Keep `NativeMethods`, `WalkedMethods`, native-word absence checks
and the existing `GraphCalls` relationships. A common native-dispatch
observer should bind the selected occurrence, typed temporaries/pointer
boxes, ordered refs, identical code/owner arguments and result/status
handling without hardcoding scratch ordinals. The actual side-effect
counter proves evaluation once. The nearby `unit_make_adder_helper_arity2` input-count
pin and `unit_local_ns_call` scratch-number pin can use that relationship
without changing their original argument/self requirements.

The existing test-only seam is `l2_driver_program` after `l2_program_build`
and inspection, before launch through `lmx_root_launch_tapped`. Extend that
tap, not production lowering, to validate and replace a real selected
callee's native word with an ABI-compatible counted probe. Preserve the
native caller/root; clear a second genuinely walkable callee. Check owner
identity, explicit/hidden inputs, distinct results and one evaluation.
A copied/path-selected callable must use the copy's descriptor, not the
original namespace descriptor. Foreign by-value input is a native-only
probe, not an assertion of walker support.

Retain `unit_callable_descriptor_direct_refused` as a bodiless-contract
negative. `unit_forward_import_refused` is an unresolved-import negative
with an additional obsolete valued-root tail; neither establishes a refusal
for a supported executable graph whose native word is empty. Existing
callable-formal/captured-whole walker gaps are separate work, not automatically
closed by changing the call instruction.

**Separate callable-formal hidden-input debt, source-traced at `71c4743`.**
The static selectors' explicit-then-hidden order agrees across
`l2_input_ft`, `l2_emit_parts`, trampoline and call contracts. The existing
formal selector, however, uses its required signature's hidden list;
`l2_method_sig_compatible` compares explicit types/result/throws without
forming the actual selected callable's hidden inputs. A descriptor requiring
only `int x` can therefore admit an implementation using free `delta`, but
the call through the formal passes one physical input to a two-input adapter.
The stronger same-arity witness uses free `a = 7` in the required callable
and `b = 11` in the actual implementation: calling with explicit 1 must
yield 12, not silently pass `a` into the actual `b` slot and yield 8.
These examples are **not executed evidence yet**. They belong to receiving
projection/call formation, not a reason to keep static C-name dispatch or
to demand equality of hidden-name lists as a new compatibility rule.
Use the selected actual's ordinary required inputs and the source priority
in [semantics §12](../docs/spec/LMX_semantics.en.md#dynamic); keep distinct arity
and same-arity/wrong-name witnesses. No author decision is currently needed.

<a id="known-structure-call-classification"></a>
### Remove known-head construction fallbacks through common call classification

Read-only audit of `c8167af`: the old executable `Model: fresh` implicit
clone and `T: b c` implicit alias paths are still live. `l2_colon_decl_shape`
and `l2_colon_bind_shape` recognize a known Structure head; the tail name's
absence selects construction in collection/checking and native/walker emission.
That contradicts the accepted [construction rule](../docs/spec/LMX_semantics.en.md#construction):
a known ordinary Structure head is a call, and an invalid/unknown actual never
turns the call into declaration or merge. This known-head correction does not
implement the separate unknown/nested-head resolution clarified by Q58.

Use one resolved executable-call classification in collection, scan, checking
and both emissions. Extend the existing `l2_bind_node`/`l2_bind_actuals` route
to identify a known Structure's procedure/occurrence as a call target, not a
second argument parser. `l2_head_is_call` currently recognizes methods, callable
formals/paths and nullary Structure forms, whereas `l2_check_struct_call`,
`l2_emit_struct_call` and `l2_ns_proc_add` still use a zero-explicit-formal
procedure. Common descriptor-based actual formation/checking must replace
the bespoke “a call of a named Structure with an argument is not built yet”
branch. Signatures are not executable statements and must not use this
statement-head decision.

Classification as a call does not promise acceptance of arbitrary arguments.
Against a zero-formal descriptor the ordinary located arity/name/actual
diagnostic is valid; a new dedicated refusal or an invented interface is not.
The current normative wording requires the general call contract but does
not explain a positive nonempty explicit interface for a headerless Structure.
Do not silently make body fields into formals or `l2_m_dyn` into explicit arity.
The no-fallback cleanup can proceed under the available descriptor without
claiming that the broader positive argument-formation gap is solved.

After all consumers use the resolved call, remove the old declaration/binding
arms in `l2_colon_bound_before`, own collection, name scan, `l2_check_body`,
`l2_body_throws`, merge scratch sizing and `l2_emit_stmts`; remove
`l2_rw_model`/`l2_rw_model_bind` and their dispatch arms. Remove their now-unused
shape/check helpers and `l2_colon_decl_room` only after checking remaining
references. Preserve `L2Declaration`, actual explicit merge, pointer receiving
admission, graph-value type projection and unknown-head definitions.
`l2_colon_model` still has other users in empty-definition and hidden-input
handling; do not delete it simply because it supplied the retired helpers.

Migrate tests by their actual subject, never by text replacement:

- Setup-only `Model: fresh` becomes explicit `fresh: merge Model` when the
  property needs an independent constructed graph (field paths, addresses,
  formal transmission or merge-per-activation). Keep the original property.
- Tests whose subject is the withdrawn implicit construction become current
  call/definition controls, not the same obsolete assertion with new spelling.
- Old `T: b c` alias tests become explicit `@: T b c` identity/admission
  witnesses only after [own-reference reception](#own-reference-cell-reception)
  works. Replacing an alias with merge would destroy the tested identity.
- Primitive copy tests and `(T: b)` / `(@: T b)` signature tests remain unchanged.
  Unknown/nested-head tests clarified by Q58 stay outside this bounded repair.

Acceptance preserves nullary body effects, explicit merge copy and explicit
reference identity/nonexecution. A known head plus an unknown actual creates
no slot, merge or binding; known actuals use the same call classification and
descriptor checking. Q57's unknown outer definition has no immediate effect.
Mutants restore tail-knownness dispatch, either implicit construction fallback,
a bespoke not-built refusal, execution of the definition, signature-as-body
handling, body-fields-as-formals, or a copy substituted for a reference.
Successful nonempty ordinary-Structure execution needs its actual interface
established and tested; neither a diagnostic nor a nullary test proves it.

<a id="c99-expression-types-versus-arena-storage-domains"></a>
### C99 expression types versus arena storage domains

Q55 already determines machine-type semantics; distinct arena pools do not
introduce distinct C types. In particular, `size_t` must resolve to its target
C-compatible base type for integer promotions and usual arithmetic conversions,
while a declared size_t cell can retain the `LMX_TYPE_SIZE_T` storage domain.
Canonical-equal C types take compatible assignment, before consulting the
primitive conversion table. Do not use equal widths as proof of type identity.

The current profile has widths/spellings, not a verified alias/rank relation.
The implementation route is target-compiler compatibility probes over the
ordinary C99 integer declarations, consumed by one arithmetic type resolver
shared by translator and walker. No header scanner or C-name registry. A target
using an extended integer type needs corresponding toolchain metadata, not
a guessed standard rank. This is implementation work, not a request to change
the author's rule. The already determined int/unsigned/ulong and char promotions
can be repaired independently; evaluate after casting both operands to the
resolved C type, not in a size_t scratch type. Pin result domain and value in
native/walker witnesses, including unsigned wrap and signed/unsigned comparison.

Read-only preflight on `c8167af` gives the following implementation slices;
no new arithmetic probe, test or repair is claimed by this inventory:

1. Share the integer promotion/usual-arithmetic-conversion algorithm across
   `l2_rw_unify` and `lmx_walk` arithmetic, with adapters from the translator's
   existing code families to the existing runtime value domains. In particular,
   formal unsigned code 34, walker typing code 3 and `LMX_TYPE_UNSIGNED` 15
   describe the same machine type, not three promotion rules. A pure descriptor
   of rank, signedness, promotion target and arithmetic representative carries
   the decision. `l2_native_expr_ty`, `l2_rw_tyof`/`l2_rw_bin`,
   `l2_native_composite_ty` and `l2_check_value_kinds` must consume that decision.
   Today they reject differing known numeric types after char promotion;
   meanwhile emitted C applies its own C99 conversions. The walker also
   performs non-int arithmetic through `size_t` scratch. Compute in the actual
   resolved C type and publish that result domain; comparison results are int.
   Assignment/call/return conversion receivers remain a separate receiving step.
2. Preserve the source identity of an ordinary `unsigned char` operand until
   that promotion step. `l2_indexed_type` currently maps the imported leaf to
   unsigned, and `l2_emit_array_load_at` prints an unsigned temporary, whereas
   the graph keeps `LMX_TYPE_UNSIGNED_CHAR`. An internal shared type adapter
   and exact imported C leaf spelling prevent premature widening. Do not
   introduce an Array-only promotion rule or new public declaration syntax.
   CHAR/UCHAR promote to int only when representable by target int, otherwise
   to unsigned. The already determined INT/UNSIGNED/ULONG cases and this leaf
   correction form the first dependency-closed source slice.
3. Add the target `size_t` canonical type/rank fact in a following slice. Ordinary
   C99 compile-only compatibility tests can compare redeclarations using
   `size_t *` with each standard unsigned base pointer. A matching declaration
   proves compatibility; equal size does not. No matching standard type requires
   explicit extended-rank toolchain metadata, not a guess. `l2_type_parts`
   currently resolves pointer spelling/depth and supplies no scalar alias proof.
   Feed the verified fact to the same type descriptor/resolver, retain the
   size_t arena storage domain, and admit canonical-equal receiving types before
   requesting a conversion-table row. A rank not yet supported by the arithmetic
   backend is implementation work, not permission to collapse it into ulong.
4. Target literal typing/ranges remain a further common repair. The current
   `l2_rw_tlit` hardcodes INT32/UINT32 limits, caps ulong at 4294967295 and formats
   it after an unsigned cast; `l2_rw_num_lit` accumulates digits in size_t.
   These cannot establish the full C99 target contract. First-slice witnesses
   use small literals/computed unsigned wrap rather than signed-overflow UB;
   later literal work needs target candidate lists and lossless range handling.

Acceptance runs genuinely native and native-cleared graph execution. Check
`int(-1) < unsigned(1)` gives false, INT + UNSIGNED gives UNSIGNED,
UNSIGNED + ULONG gives ULONG, and CHAR/UCHAR promotion matches target limits.
Observe intermediate result domain as well as final value: nested unsigned
wrap must happen at its own operation width, not only at the final store.
The size_t slice adds target-conditioned mixes and alias-equal assignment
without a converter. Existing mixed-int/size_t-refusal tests migrate only
with that slice; final receiver conversions such as int-to-char still apply.
Mutants restore differing-type refusal, prematurely relabel UCHAR as UNSIGNED,
skip promotion, compute through size_t, infer alias by width, or call a
conversion receiver inside an arithmetic operator.

The integer resolver must return “not an integer domain” for pointers/text,
not establish a blanket language ban. Machine typed-pointer arithmetic and
comparison remain governed by L2/C99 ([§18](../docs/spec/L2_spec_en.md#lowlevel-address));
portable references in the L3 walker do not acquire numeric-address operations.
Use precise invalid-L3-operand and incompatible-receiver controls. Division
by zero must not be executed as an undefined native-C witness; existing walker
zero-divisor checks are a distinct runtime control. No Array bounds policy changes.
Lexical-local identity is not required to test formals/own cells/resolved paths,
but must land before claiming correct repeated, shadowed or hidden machine-local
operands: a correct arithmetic resolver cannot repair selection of the wrong cell.

<a id="c99-pointer-cell-storage"></a>
### C99 pointer-cell storage is not a pointer-value conversion

Read-only audit on 2026-10-01 found a pre-existing storage mismatch, separate
from the new argument-transport ABI. At source checkpoint `0c5dd61`,
`lmx_pointer_new_owned`, `lmx_pointer_value_known` and
`lmx_pointer_store_known` in `dev/l2src_sandbox/lmx_value_owned.lm1:135–161`
initialize/read/write every pointer cell through `void **`. Generated native
code exposes a typed pointer cell through its real typed address, for example
`int **`, and stores through that address. The frozen focused run
`portable_reference_typed_eval_20261001_20` contains both accesses in its
places/formals generated sources; its green result is not an optimized-C99
storage proof. No optimized wrong result has been measured by this audit.

C99 permits conversion of an object-pointer **value** to/from `void *`; that
does not make an `int *` object accessible through a `void *` lvalue. The
effective-type/access rules are a separate constraint ([WG14 N1256,
§6.5 paragraphs 6–7 and §6.3.2.3](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1256.pdf)).
GCC can exploit type-based aliasing at ordinary optimized settings
([GCC optimization options](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html#index-fstrict-aliasing)).
This is an implementation defect against the adopted C99 types, not a request
for a new language rule or a pointer-specific exception.

The bounded follow-up must give pointer allocation, native typed loads/stores
and walker loads/stores one C99-valid storage contract while preserving the
actual language cell's address. Do not expose an argument transport box as
`@p`, add a per-Structure registry, roll back the common call ABI, or treat
`-fno-strict-aliasing` as the repair. Canonical transport objects
`void *l2_arg_refN` and `LmxWalkValue.ref` genuinely have type `void *`; their
consistent transport access is not this defect.

The compiler still has the declared type in `L2Declaration.contract`,
`l2_contract_formal` and `l2_type_parts` (word, depth, qualifiers). Native
cell construction/load/store can therefore use that exact type, including
`sizeof` and typed null initialization. Relevant emitters are
`l2_emit_cell_new_ty`, `l2_own_cell_load/store`, the corresponding path
load/store and pointer-Array construction. In contrast, runtime witnesses
currently retain a closed integer type id and range stride, not the compiler's
`l2_foreign_name/depth/const` mapping. Do not interpret an arbitrary foreign
id by guessing a process-global C type.

A complete repair must close this runtime projection as well as native
emission: walker value load/store, working publication, addressable formal
storage, pointer-Array elements and graph copying. Copying same-type bytes
preserves storage representation; copying a typed pointer into a `void *`
temporary does **not** by itself perform a C99 pointer conversion. Either
retain exact generated typed storage operations through the existing contract
boundary (the runtime binding is not yet designed), or explicitly establish
the supported target's pointer-representation contract before relying on
bytewise canonical transport. Equal sizes alone prove neither conversion
identity nor null representation. This is an implementation choice still to
resolve in the bounded storage repair, not an adopted registry or language
extension. The existing pool `profile` means qualifier/receiver identity and
must not be repurposed for this purpose.

Owner-run diagnostics should compare a same-cell typed write followed by a
generic helper read at `-O0`, `-O2`, and `-O2 -flto`, plus a consistent
`void **` control; a diagnostic-only no-strict-aliasing run may attribute a
failure but cannot establish correctness. Include the real generated
places/formals witnesses and inspect the generated access types. Matching
unoptimized/optimized outputs alone cannot prove effective-type compliance.
Do not run a competing compiler while the current writer owns the build slot.

<a id="one-complete-lexical-graph"></a>
### One complete lexical graph

Common E graph emission restores the supported subset, NOT full acceptance.

First bounded repair is now verified WIP: E uses the existing hosted numeric
field and `l2_rw_enter/leave` paths, with the duplicate root-only
`l2_rw_cblk[64]`, its catch search and comments removed. The previous
`unit_root_for_refused` omission did not justify accepting a native-only
success: the updated test requires retained FOR/OWN_OF/SET_OF frames.

`build/l2_harness/root_hosted_graph_20260930_final`: 30/30 targets GREEN,
27 fixtures including all twelve preceding native-gate migrations. Four
fixtures (`unit_root_for_refused`, `unit_root_hosted_controls`,
`unit_root_deepif70`, `unit_root_hosted_catch`) run the same generated binary
twice. The test-only driver first asserts a nonzero compiled root native word
and a nonempty physical operator graph, then clears only the native word for
the second run; ordinary dispatch selects the walker. Observations cover sum6,
nested counters/break/continue, sibling scopes, size_t 4294967296, actual
hosted-field path reads/writes, nested catch and 70 nested if bodies.

Four assertion inversions in `root_hosted_graph_20260930_mutants` failed with
the intended value mismatch in both modes. All were restored before the final
gate. Translator, driver and four source fixtures match the staged evidence
byte-for-byte. Translator blob `1e2a3d4dbad948777a58cd4b3b5d0820a4a364ae`,
SHA256 `691E7F9D74DEDB3AF26F91FFC214DDF6730AAA5ED32FD256375EF588E5BD2F0B`;
driver blob `7fec045240d613ce05cfa16b6021ad8c2b22b32e`;
harness at this run `919668593c4fe2e475918b0683286938ac97239a`.
These are focused WIP results, not a full generated-suite verdict or a pushed
translator checkpoint. Genuine root no-formal/no-lexical-parent distinctions
remain. This repairs one omission, not the duplicate-body/layout defects below.

1. l2_m_kids + l2_m_steps still puts data before an operator tail. Consolidate
   unit_base+i/ns_base+rank/mres_base+r formulas into physical location helpers,
   then assign existing own_uchild/own_fchild/for_uchild metadata in source order.
   Root source is l2_cur_unit, not filtered l2_e_fields.
2. l2_emit_unit/l2_emit_local_bodies allocate canonical source control bodies,
   while l2_rw_body allocates another step-only lmx_walk_plain. Populate and
   execute the same canonical body. No field-only or step-only companion.
3. lmx_walk_body already scans mixed children and skips non-operator cells.
   No runtime execution-order/name index is needed.
4. Implement missing operator representations instead of deleting the graph
   on quiet walker refusal. Preserve lone string expressions too.
5. Capture/merge/T7 consumers must stop assuming that a prefix contains all
   data. Use common graph-copy identity handling for canonical body references.

Witnesses: lexical ordering, retained operator/literal graph after native
execution, same L3 graph executed with its native word cleared in a test, and
M\while\j resolving to the exact body executed by WHILE.

#### Next dependency-closed identity slice

Canonical body identity can precede lexical-order reallocation, but it cannot
be a translator-only pointer substitution. These anchors describe the active
`build/opus_wt/dev/l2src_sandbox/l2trans.lm1` inspected at SHA256
`0870A8F68B72BE22B61B40050155D16B0365DE79B4560411480E0E5553C3C92C`,
not the stable mirror and not completed implementation.

The existing producer is already split in two. `l2_for_node`,
`l2_for_uchild`, `l2_for_nkid`, `l2_for_mi`, `l2_for_parent` and
`l2_for_stmt` are allocated by `l2_for_reserve`, filled by `l2_for_add` and
laid out by `l2_layout_owns`. Unit construction allocates `l2_b<fid>` in
`l2_emit_unit`; runtime local named-Structure construction allocates
`l2_lb<t>_<fid>` in `l2_emit_local_bodies`. Native method prologues recover
the same lexical body as `l2_h<fid>`, and own/path addressing uses that handle
with the already assigned `l2_own_fchild`. The duplicate consumer is
`l2_rw_body`: it allocates a second step-only `lmx_walk_plain`, populates it
from slot zero and gives that different Structure to the control operator.

Add `l2_for_steps[fid]` to the same reserve/copy/free lifecycle. The quiet
count pass resolves the active source body with
`l2_for_find(l2_scope_host())`, records its direct operator count, and the
emit pass must reject any changed count. Preserve every existing
`l2_for_uchild`, `l2_own_fchild`, `l2_own_uchild` and `l2_m_kids` value:
allocate the one lexical body to
`l2_for_nkid[fid] + l2_for_steps[fid]`, and append its operators beginning at
the old `l2_for_nkid[fid]`. Both `l2_emit_unit` and
`l2_emit_local_bodies` use this width. Replace `l2_rw_body`'s allocation with
population of, and a reference to, the exact body handle for that source
entry. Runtime-local population must use the existing
`lmx_walk_program_roles()` accessor rather than assuming that the builder's
local `l2_rw_roles` name is in scope. It must not create a template,
descriptor or other companion Structure.

The same runnable slice repairs `lmx_walk_load_code/load_node`: preload only
the expression operands actually evaluated by an opcode and the body operands
defined by IF/WHILE/UNTIL/FOR/PAD. Traverse the mixed children of those
canonical bodies so their OWN/OWN_OF/SET_OF rows are loaded, but do not treat
LIT/AT/OWN metadata, a CALL's receiver/code, arbitrary lexical descendants or
an uncalled nested callable as caller-owned executable state. A canonical
body's structural parent is its lexical body, not the operator referencing it,
so the old `child.parent == operator` test alone misses its working cells.
`lmx_walk_body` already skips non-operator children and needs no parallel
execution-order structure.

`lmx_copy_value` currently retains a whole Structure whenever its head is an
OP/ROLE record. Remove only this extra terminal shortcut: ordinary frames,
their operands, canonical bodies and declared cells use the existing
operation-local copy map. Bare OP/ROLE records remain terminals by address.
Require copied `operator.body` to equal the copied path-selected body, both to
differ from the originals, repeated source references to map to one
destination, equal distinct cells to stay distinct, the hosted field cell to
be copied once, and `native` to remain verbatim. Update the obsolete K-OT1
shared-frame assertions in `lmx_walk_selftest`; retaining bare role identity
is still a valid check.

The minimal pending witnesses are: `unit_root_hosted_controls` on the same
native and driver-cleared root artifact; the actual-walker
`unit_walk_body_path_while` and `unit_walk_body_path_for`, with a structural
observer tying WHILE/FOR's body edge to the lexical body that owns `j`; one
uncalled nested method whose invalid entry-load operand must remain untouched;
and a copier selftest for fresh frame/body/cell addresses, preserved alias
topology, role identity and independent execution. Mutants must restore
`lmx_walk_plain`, allocate only `l2_for_nkid`, shift field slots, omit
canonical-body loading, preload the uncalled callee, retain the headed-frame
terminal shortcut, bypass the map for one repeated body edge, duplicate the
hosted cell, or copy a bare role record. Each mutation must fail its specific
identity/runtime observation rather than an unrelated text pin.

Top-level method/T7 bases need not move in this bounded slice; their eventual
source-order reallocation remains open. Capture constructors (`l2_mad_emit`,
`l2_emit_mad_construct_one`) and T7 frame-pack reconstruction remain separate
manual-copy bypasses. Ordinary-copy success does not certify them: they must
subsequently use the same complete instance construction/copy contract before
global graph acceptance and the capture/T7 witnesses. This section chooses no
Q58 head-resolution rule.

### Every statically known executable body compiled

Capturing nested methods are still stubbed by l2_emit_body_in and excluded
from native-word/trampoline emission. Existing explicit+hidden ABI suffices:

1. Emit actual bodies using l2_cap_dyn_add/l2_dyn_add and l2_emit_sig.
2. In native trampolines share l2_rw_arg_fb's resolution: supplied hidden input
   wins; absent input reads its lexical declaration through self.parent.
   Explicit formals do not acquire this fallback.
3. Share captured Structure type/admission-map lookup with native paths:
   l2_cap_arg_ns, l2_node_seg, l2_d105_emit_slot.
4. l2_mad_emit and l2_emit_mad_construct_one preserve the matching native
   implementation for unchanged bodies. Remove walker-subset prerequisites.

Use make_adder, a3_caller_binding, a3_node_path/direct, capture_struct_* and
typed-result twins, with actual native-pointer assertions. Existing success
can still be walker-only success.

PAP/T7 additionally needs the already-decided steps/merge-callable-r48.md
S2 → S4 → S3 repair: preserve full formal interface; merged values are defaults,
not removed formals. Receiving signature is an admission constraint, not
another operand. Do not attach the original native address to today's reduced
incompatible signature. Explicit y=25, y=0 and a later omitted y must give
26, 1 and the original default result 6.

lmx_graph_copy_owned preserves native, but lmx_merge_owned still clears the
result root unconditionally. Current L2 §13 and the semantics book/Q44 already
require preserving the applicable implementation. Preserve the matching
unchanged body's implementation, never blindly the first operand's address
after code replacement.

## Concrete §8 route after clean-kernel

1. Make separately compiled L2 libraries actually executable. The generated
   `l2_program_graph()` getter now exists, but `l2_emit_library_wrappers` still
   nulls `l2_library_unit` and fails open; merely assigning the getter would
   also leave `l2_program_arena`/the unit backed by an automatic
   `LmxRoot l2_library_root` whose lifetime ends with the wrapper. The current
   `unit_lib_pair_a/b` gate proves LINK/SYMBOLS only, not the required runtime
   41/42 results.
   Since slice 174 (2026-10-23) libraries are executable through an
   owner-supplied construction; see the section below.
2. Fix the common runtime construction ABI: propose explicit owner-supplied
   arena/unit construction, with no nested `lmx_root_open` and no replacement
   of `current.message.graph`. Library open currently opens a root, root needs
   List, and a ported List would open another root; `profile:runtime` only
   suppresses polling. No List-name exception and no persistent parallel graph.
   Slice 174 removed library open; its construction opens no root (below).
3. Replace lmx_list_owned and declarations with L2; link without its old body;
   run growth/removal and child/root/mail consumers. The still-L1 consumers
   call the ported functions through their direct machine entry, which the
   author permitted on 2026-10-23 (L2 §20). Slice 178 (Verified178) does it
   for the List: `l2trans --library --machine NAME ... --header FILE`
   translates a machine module, `src/l2src/lmx_list_owned.lm2` is the
   maintained source, and the build writes its L1 module and header in place
   of the old body. A machine function's declared exit has no C ABI yet
   (MACHINE-STATUS-CHANNEL); its operators are C99's (L2 sections 17, 21),
   and since slice 179 its calls take the call's common binding. Every
   runtime row of the smoke runs through the L2 list (a mutant of
   `lmx_list_value` stops them all); broad tests of growth, removal and the
   child/root/mail consumers come after the self-build.
4. Port dependency-closed runtime groups: storage/arenas/pools →
   values/arrays/graph → copy/merge/admission/calls → mail/Thread/root →
   walker/L3 interpreter. Maintained .h.lm1 also counts as handwritten L1.
   Slice 180 (Verified180) ports the first module of the storage layer: the
   arena's index of its arrays, `src/l2src/lmx_range.lm2`, a machine module
   whose L1 the build writes in place of the old body. Its records and the
   prototypes the kernel calls stay in `lmx.h.lm1` and `lmx_arena.h.lm1`
   in this slice (handwritten L1, OPEN). The author clarified on 2026-10-24:
   generate the arena's and pools' declarations as L1 strings with L3 code
   in the existing L2/L3-to-L1-to-C chain, without a new mechanism in L2
   ([verbatim source](https://gitlab.com/michael0xf/lmx/-/blob/6fed1308ba1c662c1f75aa0765a2cb85fb1c3edd/LMX_blog/2026-10-24.md)). Codex's earlier layout
   question is withdrawn; the generation remains to be implemented, not
   waiting for author approval. Continue towards the self-build in small steps;
   the pools and the arena come next. Slice 181 (Verified181) ports the
   pools, `src/l2src/lmx_pool.lm2`, whose header `lmx_pool.h.lm1` the build
   now writes as well; the arena comes next. Slice 182 (Verified182) ports
   the arena's block list, `src/l2src/lmx_arena_blocks.lm2`, after a call
   through a C function pointer a machine function holds became the C door's
   role; the arena's manager comes next. Slice 183 (Verified183) ports the
   arena's manager, `src/l2src/lmx_arena.lm2`: the storage layer's bodies
   are now the build's products. Their declarations -- the records and
   prototypes in `lmx.h.lm1`, `lmx_arena.h.lm1` and `lmx_arena_blocks.h.lm1`
   -- come next, as L1 text that L3 code of the build writes, with no
   hand-written header left as a fallback. Slice 185 (Verified185) does
   that: `decls_write_all` in `tools/l2/build.lm2` writes the whole
   `lmx.h.lm1`, `lmx_arena_blocks.h.lm1` and `lmx_arena.h.lm1` and their C
   headers before any consumer, the stage's hand-written copies removed; the
   bytes are the old ones, and the quick bootstrap passes with them. Slice
   186 (Verified186) ports the first module above the storage layer, the
   interned character table, `src/l2src/lmx_chars.lm2`, with the header the
   build writes; values and the graph come next. Slice 187 (Verified187)
   ports the owned character tables and the Arrays of references, slice 188
   (Verified188) the arena's references and the owned scalar Arrays, slice
   189 (Verified189) the temporary-frame store, whose header the L3
   generator writes, slice 191 (Verified191) the values module, slice 193
   (Verified193) the source names of the graph, whose header the L3
   generator writes too, slice 194 (Verified194) the physical mark and
   sweep of the graph, with the collection's header the L3 generator
   writes.
   Slice 195 (Verified195) removes a measured translation obstacle: the
   existing frontend keeps each successfully parsed predef document for
   the program's lifetime. The same GC translation takes 2 s, not 300 s;
   the quick bootstrap passes in 1124 s, with unchanged emitted code.
   This does not port another module or the frontend itself.
   Slice 196 (Verified196) gives all four predef readers the existing L1
   import path rule and traversal of multi-path predefs. The indirect GC
   declaration control passes; quick bootstrap 0 in 1117 s, emitted
   runtime/module/header bytes unchanged. Subsequent slices197–203 port implements,
   graph copy, merge, call, mailbox, clock, process deadline and scheduler to L2;
   22 of35 runtime modules are ported. Their maintained declarations are ordinary
   L3 output text, not a new L2 layout mechanism. Verified203 (`912fb510`) executes15 header writers
   before consumers; one quick bootstrap exits0, smoke6/0, G1 builds G2,32 expected
   equalities and manifest148 pass. These remain bootstrap-tool generations with
   handwritten L1 driver/translators and13 runtime modules, not S8.6. Verified204 (`d7cfc918`) adds
   turn/settle (9 functions,6 public entries),17 L3 declaration writers; quick bootstrap0,
   smoke6/0, G1 builds G2 in the observed1414s;26 equalities/normalized EXE/manifest135 pass.
   Its real native attach/mutation/read witness returns43/failed0 and the new frontend
   reproduces the same executed L1/C.24 of35 modules are ported,11 remain; true S8.6,
   arbitrary runtime-callable/Q49 and mail T01–T26 stay OPEN. Verified205 (`737d6cec`) ports service/manager,
   29 functions/23 public C entries;19 L3 writers preserve header bytes and explicit registry/API ownership.
   One quick bootstrap0 in observed1438s, smoke6/0, G1 builds G2; both start/hash/replace the tool.
   26 expected equalities and normalized EXE pass; manifest144 passes both the language verifier and independent sha256sum.
   The native witness retains attach/value43 and reads callback-count1→0/routes1/failed0; the new frontend
   reproduces its already executed L1/C without rebuilding/rerunning.26 of35 modules are now ported,9 remain.
   Verified206 (`09114b1d`) ports running manager/OS lane:18 L2 functions,14 public C entries and2 OS callbacks;
   20 L3 writers preserve header bytes before consumers. One quick bootstrap0 in observed1517s,
   smoke6/0, G1 builds G2; both start/hash/replace.24 expected equalities/normalized EXE pass;
   manifest116 passes language verification and independent sha256sum. Real OS lane writes42→43,
   distinct main/worker IDs, ready1/count1/failed0; new frontend reproduces executed L1/C, no extra C rebuild.
   28 of35 modules are now ported,7 remain; this adds no TLS/global/root/arena or language/admission rule.
   Inherited unported Thread TLS remains explicit debt, not silently removed or claimed library state.
   Verified207 (`24fe2c48`) adds child/orphan/Thread collector,18 L2 functions;22 L3 writers before consumers and unchanged headers.
   One quick bootstrap0 in observed1577s, smoke6/0, G1 builds G2;30 equalities/normalized EXE,
   manifest144 pass language verification and independent GNU. Native values: before0→after1,copy43/source42,
   adopted1/old0,held1/released0/reclaimed1,GC generations1/1,failed0; new frontend reproduces executed L1/C.
   31 of35 modules are ported,4 remain. No new language/parser/admission/state mechanism.
   Verified210 (`e35d761c`) ports reparent/Thread/Root together:122 L2 functions/96 existing public C entries;
   25 L3 writers plus the inherited TLS declaration before consumers. No new grammar/admission/hidden owner graph.
   The common address projector names real C storage; selected-os methods use existing selected identity.
   RED01's missing Thread header is preserved. Corrected recipe writes all L1 headers before any C translation.
   SHORT02 exits0 in observed1631s, smoke6/0; G1 builds G2 and both start/hash/replace the working tool.
   32 independent equalities/EXE-SAME1 pass; manifest188 passes the language verifier and independent GNU.
   Actual native values: reparent29->57/other11, Thread binding1/1/errno61->62/lane43,
   Root42->43/other100/report/close0/failed0. New frontend reproduces executed L1/C, no C rebuild.
   34 of35 runtime modules ported; no separate Verified208/209 or duplicate full chains.
   This is still not S8.6 or uniform native/walker approval. Next: walker and its explicit context/qualified-root
   protection, then toolchain/canonical closure. Do not copy globals into a C shim/hidden owner field or drop guards. See
   Verified211 (`11bc76bc`) moves28 stateless walker value/storage/numeric helpers to maintained L2 and deletes their old L1 bodies;
   100 engine functions and its explicit-context/global-root debt remain L1. Counter34/35 does not increase.
   Native values:41->42/snapshot41, full-width size_t-2->-3, present-null1, char refusal1/65/temp43,
   sum42/overflow12/division12,failed0. Existing Reparent/Thread/Root assertions still pass.
   One SHORT terminal marker0 failures/smoke6/0; G1 builds G2, both start/hash/replace, working/G2 rawcmp0.
   20 expected equalities/EXE-SAME1 and manifest127 pass; manifest also independently checked by GNU.
   Outer exit is unavailable after exec-handle recovery; actual child build/start/hash exit0 records and terminal marker remain.
   This is partial runtime-TU body closure, not all live headers/source dependencies, uniform native or S8.6.
   Verified212 (`6ecea001`) fixes the concrete cross-unit graph-store bypass: no local qualifier construction had meant no native
   physical guard. A runtime sealed Point's y changed2->3 through int*, while the actual walked callee refused INVALID.
   Common emitted graph stores/publication now check the physical profile regardless of source inventory; explicit
   direct-machine C ABI is preserved. Same host.o/new native provider refuses INVALID/exit3; ordinary FE reproduces its L1/C.
   One full SHORT212 exit0 in observed1658s, smoke6/0; G1 builds G2, both start/hash/replace,25 equalities/EXE-SAME1.
   Manifest148 is verified with the language tool and GNU. Runtime C/prod/observe equal211;25 L3 writers and34/35 remain.
   No full C-effect system, uniform native/admission/Q49 or S8.6 claim.
   Verified213 (`e352b290`) moves11 remaining Lmx declaration headers to L3 output strings:36 writers+9 APIs,5 parser headers still open.
   Ten L1 files are raw-equal, deliver loses only a3-byte BOM; all11 Cheaders match212. Original35-pin RED remains;
   independent BOM normalization passes, final39 pins/EXE-SAME1 and manifest138/0DA1C17E pass language/GNU checks.
   GCC-MM selects39 kernel Cheaders only from generated213; no restored handwritten fallback in the checked staged recipe.
   One full SHORT outerexit0 in1731 observed seconds, smoke6/0; genuine G1->G2/start/hash/replace, working/G2 rawcmp0.
   Body counter34/35 and full sourceclosure/native/admission/Q49/S8.6/mail debt remain unchanged.
   Verified214 (`40914045`) moves18 walker classification/throws/construction fn to L2,46 exports;82 fn+1sub/globals remain L1.
   Native03 key9/ordinal1/implicit1-2/classified3,OP53->111/sealed refusal1/failed0; previous values still pass.
   The lost direct compiler exit is not invented; actual RUN03 exit0 and saved CC command/log/fresh EXE remain.
   One SHORT214 outerexit0 in1768 observed seconds, smoke6/0, real G1->G2/start/hash/replace, working/G2 rawcmp0.
   New FE reproduces executed L1/C; module/API/Cheader rawcmp0,47 prior expected pins/EXE-SAME1,
   manifest124/99F56B92 verified with language/GNU; canonical native source9D6C468D updated after terminal.
   This remains34/35 partial body closure, not source-closed S8.6, uniform native/admission/Q49 or mail.
   Verified215 (`6c479303`) moves17 source-check/order/activation-place/native-result fn into L2,63 exports;65fn+1sub/globals stay L1.
   Actual native01 CC/RUNexit0 preserves41->42/snapshot41/wide-2->-3/key9/sealed refusal1/failed0; no old driver.o.
   One SHORT215 outerexit0/1752 observed seconds,smoke6/0/G1->G2/start/hash/replace/working-G2 rawcmp0.
   New FE reproduces executed L1/C without recompiling/rerunning it;16pins/EXE-SAME1/manifest179 verified by language/GNU.
   All4 S8.1 logs retain actual values. Source reachability13/17 is not individual dynamic coverage; native/general admission/Q49/S8.6/mail stay OPEN.
   Verified216 code`201938e9` has a completed bootstrap, manifest and main raw readback, not a source-closed self-build claim.
   It moves35 existing bodies (19+16) to L2:63->98 exports, sourceB06AEC80/engineDD67F970/recipe8604B631;
   31 top-level L1 fn,3 program globals and the ifdef observer remain. Explicit qualified/retained guards are preserved.
   The new walk.h prototype is actually printed by executing the L3 writer before consumers: L1B4663C8E/C578553C.
   Actual native216 FE02/L1exit0/C2F9568D5, one strictCC02 exit0 in6.896s/EXE71D4A454/RUN02exit0 retain the real values.
   Ordinary FE09098687 reproduces the executed L1/C without another C compile/run; runtime CA0912871/prod5194C29A/observe61448AE1.
   ONE SHORT216/session7840 runs12:54:11->13:26:01 UTC,1910 observed seconds, actual outerexit0,smoke6/0,13checks0roots.
   G1 genuinely builds G2; both start/hash/replace, G11AD68095/G2+working708A39F4, working/G2 rawcmp0.
   L1E556B77A/C1AB8B2BB match independent seed/peer; EXE-SAME1/session13864 exit0 and final17pins language74992/GNU0.
   All4 S8.1 logs retain41/41/42/42/43/42,A1=101/A2=43,runtime142/field map/refusals30/33/34(y2)/callable3->8.
   Those runs use two owner EXEs/eight library objects and the production runtime, not four owner C compilations.
   Frozen215 is unchanged. Finalmanifest565 language51767/81843 and GNU0, SHA C284542E;90 owned paths/13 raw Git blobs match published main.
   Nine patch receipts are re-emitted as -U0 with raw-equal replays, no source/compiler/runtime/program rebuild or change.
   Full source/native/general admission/Q49/S8.6/mail remain OPEN.
   Verified218 code`98ee7764c938df6907014027edfba71613c5562a` is pushed; push/fetch/ls-remote main and132 exact owned
   raw Git blobs match pinned local bytes. Its bootstrap/runtime result is accepted within the boundaries below.
   One combined25-body move (draft21719 +2186) gives123 exports/6 remaining top-level L1 fn/3globals/ifdef observer;
   source6569145D/engineFEED32E6/recipe6FEE6135. There is no separate217 bootstrap or weakened qualified/retained guard.
   Actual native218 strictCC01 exits0 in6.758s, EXE951E0125/freshRUN01exit0 retains the real values/failed0.
   Ordinary FE9E288AA9/source09649180/C0C476E32 reproduces executed L1/C11715967/8FD4ABDC;
   GNU rawcmp0 and language2pins pass without another C compile/run. Native helpers are not genuinely walked-body coverage.
   ONE SHORT218/session36182 runs13:55:48->14:26:12 UTC/1824 observed seconds, actual outerexit0,smoke6/0,13checks0roots.
   G17F3E7943 genuinely builds G2+working3DB51437; both start/hash/replace, working/G2 GNU rawcmp0.
   L179B5C38E/C7DB772AD match an independent seed pinned before G1 and peer pins before both G2 outputs.
   Runtime C4E4DB5AA/prod7098BDC6/observe199B506D. All4 existing S8.1 logs retain41/41/42/42/43/42,
   counts42/42/43, then A1=101/A2=43; runtime142/p.y42/p.x1/p.pad9/q.w10, refusals30/33/34(y2)/callable3->8.
   Links use the production runtime, not the observed object. Final17pins language9684/GNU0 pass;
   EXE-SAME1/session70522 exits0; manifest612/110AB3D9 generation72019/GNU0 pass.
   Language manifest verification44765 exits0/612files0failed;218 publication/raw main readback are confirmed.
   Full35 runtime LM2 sources are added to `dev/l2src_sandbox/`:34 raw-equal frozen218; walker values only loses2 EOF LF
   (stage6569145D->canonicalDEC369EB). All70 expected path/hash pairs pass language7794/GNU0.
   This is source-control promotion, not integrated canonical preparation: the old active L1 route and handwritten compiler/P0 remain.
   No25/25 body-coverage or source-closed S8.6 claim; draft219 is excluded. Globals/retention, remaining bodies/observer,
   external BASE/mixed bootstrap and all clean-kernel/native/general admission/Q49/whole §§8/8a obligations remain OPEN.
   See [packet218](witnesses/fix218-20261025/notes.md),
   [packet216](witnesses/fix216-20261025/notes.md),
   [packet215](witnesses/fix215-20261025/notes.md),
   [packet214](witnesses/fix214-20261025/notes.md),
   [packet213](witnesses/fix213-20261025/notes.md),
   [packet212](witnesses/fix212-20261025/notes.md),
   [packet211](witnesses/fix211-20261025/notes.md),
   [packet210](witnesses/fix210-20261025/notes.md),
   [packet207](witnesses/fix207-20261025/notes.md),
   [packet206](witnesses/fix206-20261025/notes.md),
   [packet205](witnesses/fix205-20261025/notes.md),
   [packet204](witnesses/fix204-20261025/notes.md),
   [packet203](witnesses/fix203-20261024/notes.md) and the
   [current closure](closure-map.md#current-kernel-state).
   Verified219 code722b30dce0a9c71027494dffa232bb2bbf60c8a8 is published;push/fetch/ls-remote main and140owned raw Git blobs match.
   This is a completed cold bootstrap, not a source-closed self-build.
   Two real bodies, lmx_walk_observe_body and lmx_walk_load_body, move to L2;123->124 exports,5 top-level L1 fn/3globals remain.
   The observer is not an API export but has an ordinary C definition in both variants. Common explicit macro0/1 config selects
   its call; both old L1 ifdef blocks are gone, with no new L2 syntax/grammar/parser, noop, C shim or hidden-context mechanism.
   Qualified/retained guards remain. Native219 one strictCC01 exits0 in7.467425s/EXEE9E20B86/freshRUN01exit0 preserves the real values.
   Ordinary cold FE778202F9 reproduces executed L1/C11715967/2DAC4952 without recompiling/rerunning that native helper witness.
   Existing language manifest/stage-copy prepares73 canonical inputs (44+7+1+8+13) from the five maintained lists into an empty stage,
   with no36 prior declaration headers,9 APIs,35 generated module L1, TLS or C-header directory. Recipe164B1330 executes its L3
   declaration writers, then full L2 module/API translations, then the common source-first C-header pass before consumers.
   The early C-pass dependency on an old pool API is removed, not replaced by a header-only FE mode or old-header restore.
   It creates52 Cheaders (45kernel+7frontend); GCC-MM actually selects39 kernel headers, all from cold219/headers/l2src.
   The other6 generated kernel headers are not claimed as dependencies. Runtime CFBAB2B85/prod0DF88B41/observe1294AEEC;
   strict compiles exit0 with181warnings each, not warning-clean. All10 smoke links use the production runtime.
   All4 native/forced S8.1 logs retain41/41/42/42/43/42/counts42/42/43,A1=101/A2=43,runtime142/nonpositional42/1/9/10,
   refusals30/33/34(y2),callable3->8. This is the existing scoped witness, not full general-admission/body coverage.
   One observed link reuses the existing forced os_walk_values p.o without program C recompilation: EXEBCE5542C/RUN0/17checks0roots.
   Trace genuinely walks os_mix/os_twice twice; existing assertions check r1=47,published last=r1,r2=21,final7, not printed values
   of every field. Production root0/root1 logs contain zero observer lines; native helper bodies are not claimed genuinely walked.
   ONE SHORT219/session82094 runs14:56:46->15:28:05 UTC/1879 observed seconds, actual outerexit0/BOOT219COLD_EXIT=0,smoke6/0/13checks0roots.
   G109E048A5 genuinely builds G2+working32B9F3DF; both startup/hash exit0 and replacements are verified, working/G2 rawcmp0.
   G1/G2 L11498EA18/CBF739B98/objectD357B0B1 rawcmp0; final17pins pass GNU0/language18630exit0.
   Warm seed->coldG1 raw2-pin RED remains: first-source-path hashing changes only the unit prefix. One-to-one prefix alpha-renaming
   yields whole-file GNUcmp0, not raw seed parity; strict raw G1/G2 comparisons are separate. EXE-SAME1/session71086 actually exits0,
   with13checks0roots. Manifest711/8E4BCBEB passes generation84525/GNU0/language66355exit0; initial707-entry packaging RED
   (wrong -01 suffix on the native L1 pathname) is retained, without repeating the successful bootstrap.
   Canonical values loses only2 EOF LF after execution, executedAE3FA5F8->canonicalC2B3D29C, with exact mechanical delta retained;
   these two source files are not claimed raw-equal. The warm seed's old headers/runtime remain an explicit bootstrap boundary.
   Ordinary preparation/bootstrap never invokes legacy PS gates or restores their old kernel headers, but their assertions still
   require migration. Handwritten compiler/P0/driver/residual walker, external BASE/tooling, clean kernel/uniform native/general
   admission/Q49, source-closed S8.6 and mailT01-T26 remain OPEN. See [packet219](witnesses/fix219-20261025/notes.md) and the
   canonical input route (`../tools/l2/inputs/README.md`).
   Verified220 code0d64c4e4a5d832d6587c073fd1d4da509a980a50 is published;push/fetch/ls-remote and113owned raw Git blobs match precommit pins.
   Slice220 moves the remaining five walker algorithms to ordinary L2 (129 machine exports).
   Its L3 declaration-only wrapper and ordinary extern unit replace the old handwritten wrapper in normal inputs;
   the same three ambient globals remain explicit OPEN debt. Cold01 C-order RED is retained, not relabelled PASS.
   Corrected cold02 starts from72 canonical inputs/84 absent generated targets and really executes both writers;
   actual C has externs41391–41393 before uses51817–51818 and exactly three definitions52008–52010.
   Strict PROD1B8F45CF/OBS5AA534C5 compile0 (181 inherited warnings each), runtime C731A2CA.
   One corrected SHORT81220 exits0 at observed17:20:18UTC after1958 observed seconds,smoke6/0;
   G1455855AE genuinely builds G2/workingA2E674F7, both startup/hash/replace,working-G2 rawcmp0.
   G1/G2 rawL177662A36/C861D7EC5/object80175D89 match,EXE-SAME1;five frozen pins pass GNU/language5files0failed.
   Initial GNU-star-format languageverify0files was not accepted;silent unsupported-line skipping is still S8.5 debt.
   All4 S8.1 logs preserve independent state/runtime values on currentPROD; existing native helper witness has one strictCC0,
   EXE6549145A/RUN0 with prior Reparent/Thread/Root/walk values, not genuinewalking all helperbodies.
   Two source patches replay from219 with no fuzz/rawcmp0. All35 named runtime modules now have maintained L2 algorithm bodies;
   this does not close driver/P0/translators, ambient qualification authority, uniformnative/admission/Q49, BASE/tooling,
   source-closed S8.6 or mailT01–T26. See [packet220](witnesses/fix220-20261025/notes.md); isolated221 remains unaccepted.
5. Port current P0/owner/text; existing .lm2 fragments are not a complete parser.
   Large failed ports were removed in 01f56f3. Gate without the L1 parser oracle.
6. Port both l2trans and the L1-to-C translator; test successor translation.
7. Port buildCore/make/finalize and gate logic, not old shell-script generation.
8. Prove two self-replacements from the tracked generated-C bootstrap.
   From slice 178 to slice 183 the tool did not compile in the available
   memory: one generated function, the program's build, held over half its
   L1 (GENERATED-CODE-SIZE). Slice 184 (Verified184) writes each method's
   frames into a function of its own; the tool compiles again and runs its
   minimal end-to-end check, and the quick bootstrap comes next, with the
   arena's and pools' declarations written by L3 code. Slice 185
   (Verified185) runs it: G0, G1 and G2 build, with one L1 and one C. It is
   today's chain (the translators and the driver are L1), not the L3+L2
   self-build.
9. Implement §8a on ported ordinary call/mail/admission layers, T01–T26.

<a id="proposed-owner-supplied-library-construction"></a>
### Owner-supplied library construction ABI (S8.1, slice 174)

**Status, 2026-10-23.** Codex accepted this route as the technical route of S8.1,
not as a new language mechanism (CODEX-OPUS-20261023-S81-OWNER). Slice 174
implements it:

- `l2trans --library --construct NAME` emits the construction export NAME, with
  the uniform adapter ABI of `lmx_primitive.h.lm1`. The export builds one unit in
  the arena of its call. It runs the unit's entry E, which holds the unit's
  declarations, once for that instance. It opens and turns no root, and no
  Message or Thread learns of the unit. A library has no module arena or unit, no
  wrapper, and no `l2_library_*` state.
- An owner built with `--provider NAME` gives its bodyless unit method NAME that
  export as its native word.
- The result is admitted to that method's declared model by the general
  analytical admission (`lmx_implements_named_view`;
  CODEX-OPUS-20261023-S81-ADMIT).
- `a1\m()` dispatches the instance's own occurrence through its native word.
- The A1/A2/B1 witness, `tests/l2/lib/`, is a smoke row of the quick bootstrap.

Not done yet:

- the free sibling and qualified-reference projection for copied callables,
  described below;
- the mutants of the acceptance paragraph;
- Q49's directional check of a called field beyond the current ABI: omitted
  inputs formed from defaults, dynamic inputs, conversions, declared exits,
  and a run-time call admission of a callable formal;
- a walked known call is admitted where it forms the input and again at the
  callee's entry; the second admission repeats the check unless the proof is
  reused (a full receiver);
- the quick bootstrap chain of slices 176 and 177 (G1/G2), deferred for memory.

Slice 175 (Verified175) fixed the seven defects found by slice 174's review
(`steps/defects.md`). The signature checks go through the common admission
mechanism, without special rules for libraries (author,
CODEX-AUTHOR-COMMON-SIGNATURE-ADMISSION-20261023T181842Z): the Consumer's
written calls are checked against the selected callable, and a provided
descriptor against the construction's own description.

Slice 176 (Verified176, a bounded slice) answers the author's
CODEX-AUTHOR-RUNTIME-ADMISSION-REVIEW-20261023T164724Z. A call through a
model's callable field receives a Structure input by the model the selected
callee's header holds at the formal's place, natively and walked; a
library's method therefore admits a Point the owner built at run time, by
the names of its places, and reads and writes it through that map. The
runner builds a links row's libraries with `--walk-methods` in the forced
mode, so their method bodies run walked. Its frontend, runtime and tool were
built and the minimal end-to-end run finished; the new quick bootstrap chain
was not run (memory).

Slice 177 (Verified177, a bounded slice) answers Codex's review of slice 176
(CODEX-OPUS-REVIEW176-20261023T2133Z) along its route
(CODEX-OPUS-ROUTE177-20261023T213911Z). The selected callee receives each
Structure formal itself, at its entry, by its own record: its header's model,
that model's reference contracts and its body's coverage. Walked, the
activation runs a RECEPTION step before the body; natively, the trampoline
admits. A call through a description admits nothing. The binding leaves an
input of another object to that reception, and the recognizer of a callable
by a part named `return` is gone. A library's method thus receives a Point
whose reference holds a non-positional Leaf, and refuses a Far whose Bare has
no `w` before its body runs. The frontend and runtime were built and a
targeted corpus replay ran; the quick bootstrap was not run (memory).

The text below is the original proposal; the arena paragraph is corrected.

This is an implementation route to validate, not an accepted new language
mechanism. `l2_emit_program_globals` currently emits the per-unit singleton
`l2_program_arena` and `l2_program_unit` and the existing
`l2_program_graph()` returns that singleton. `l2_emit_library_wrappers` keeps
separate singleton `l2_library_message`, `l2_library_unit` and
`l2_library_opened`; its exported invocation helper calls the generated native
method with `l2_library_unit` and its selected occurrence. A getter therefore
fixes neither wrapper lifetime nor instance ownership.

The proposed construction boundary takes an arena owned by the caller and
constructs/returns one ordinary library unit in that arena. It does not open or
turn a root, borrow a temporary root arena, publish the unit as
`current.message.graph`, or create a companion graph. The owner retains the
arena and closes it once after all library instances. Exported invocation must
take the selected unit instance (and the required owner context) explicitly.

That boundary is not multi-instance-safe until generated bodies also stop
consulting singleton module state. In current `l2trans.lm1`, emitted allocation,
call and retained-graph paths read `l2_program_arena`; method emission chooses
`l2_program_unit` through `l2_unit_ref` for program-part/nested methods; and the
library invocation helper reads `l2_library_unit`. Removing those reads must
not introduce a hidden module object/field or disguise the same singleton
behind a new accessor. The following source audit refines the proposal;
these repairs are not implemented or runtime-verified yet.

Ordinary unit-level native methods already obtain their lexical space as
`node`; the upper body's occurrence is `self`. `l2_occ_expr` and
`l2_tok_method_occ` merely project known child slots. Named/type Structures,
merge results and qualified roots also have existing physical references in
unit children. A qualified root's `parent=0` does not remove that reference.
The parallel `l2_program_qualified_roots[]` is therefore not a new source of
language identity: an instance-taking host accessor can use the unit's
ordinary child reference.

For a nested/part/copied callable, neither its immediate parent nor its
topmost ancestor identifies a module instance. Copy preserves/remaps the
ordinary parent/reference graph; merge and capture can attach the result to
another container. A native body that calls sibling S after its own occurrence
was copied under C must use the appropriate ordinary free/captured physical
reference, not singleton `l2_program_unit[slot(S)]` or an inferred top parent.
The existing `l2_hidden_from`/call hidden-actual and capture routes provide
the mechanism to generalize beyond their present numeric/partial-Structure
coverage. Extend that resolved reference projection to callable/named/qualified
values while preserving caller-supplied input priority, lexical fallback and
normal copy remapping. Do not add a companion context graph or a hidden unit
field to compensate for incomplete free-reference lowering.

Arena ownership is separate invocation data. It already travels through the
ordinary native invocation path: every trampoline takes the call's arena
(`lmx_call_arena`) and passes it to its method. The method's local
`l2_program_arena` is bound to that `l2_call_arena`. It aliases invocation
data; it is not a read of a singleton. In the 173 tool, 144 of 144 methods do
this. Earlier text here said that the trampoline ABI dropped the arena; that
was out of date. The literal table need not
be a persistent instance payload: `lmx_char_cell(arena, value)` already obtains
immutable character cells from the arena; mutable declared cells remain
distinct. Construction receives the owner's arena and returns the unit;
the public adapter selects its exported occurrence and uses ordinary dispatch.
The remaining prerequisites are complete free-reference/capture lowering and
arena propagation, not a newly asserted language-level module context.

The acceptance witness must extend the existing link/symbol gate with one
owner, two independently constructed instances of the same library (`A1`,
`A2`), and one instance of another library (`B1`). Give each an observable
mutable field and interleave calls so the results are, for example,
`A1=41, A2=41, B1=42, A1=42, B1=43, A2=42`. Require three distinct nonzero
units in the owner's arena, persistence across calls, unchanged owner graph
identity, no library-side root open/turn, and one final owner close. Mutants
must reject restored singleton arena/unit state, shared `A1`/`A2` mutation,
constant-only 41/42 stubs, a nested root, `current.message.graph` replacement,
and premature owner storage release. Add a copied/merged callable that reads
a free sibling or qualified-root reference; its result must follow ordinary
reference/copy topology, not the singleton original or the structural top.
