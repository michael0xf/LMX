# Maintained L3/L2 source package

**Linux initial host:** [native bootstrap and C seed kit](../dev/linux_bootstrap/README.md).
**Tracked C snapshot (4 Dec 2026):** [`seed/`](../seed/README.md) is for the L2 chain what `lm1/build` is for the L1
chain: the generated C and headers of the accepted stage from which `gcc` alone builds the tool, the hosted frontend and
the runtime object (`tools/build_from_seed.sh`). The two seeds are separate. [Rule](../AGENT_RULES.md#build2-and-seed).
The Linux recipe uses `LM_CC`, then `CC`, then `gcc` from `PATH`, with POSIX
feature definitions and pthread compilation/linking. A compiler setting is one
executable path or name. Bundle executables retain their `.exe` names and are
native ELF files on Linux. The bootstrap notes distinguish initial source
recovery from the normal graph-route runtime and hosted compiler chain.

**Mandatory build policy, 2026-11-18:** read [to_fable2_fast_build.md](../to_fable2_fast_build.md).
The normal development and acceptance cycle rebuilds affected components and necessary dependents, reuses
compatible artifacts and runs targeted checks. Whole G1/G2/fixedpoint and the full suite have separate triggers
in that guide; neither is required merely for another edit, slice or commit. `bootstrap quick` still builds
whole generations. Dated receipts below record past runs, not a mandatory checklist for every new change.

**2026-11-15 target change:** [M13](../next_core_tasks_v3.md#flat-lmx-descriptor) and
[M14](../next_core_tasks_v3.md#explicit-compilation-plan) require unified data, independent locals without
write-back, variable arrays, parent/length/storage and arena tables for capacity/call-native descriptors.
ToLmx(Thread) saves its arena tables. Known native calls are direct C calls. Explicit sys\compile
replaces edit tracking/native reset; mandatory executable-code snapshots are cancelled.
Sys\endturn exits through finally to the normal turn boundary; it does not compile by itself.
Implementation is OPEN; dated receipts below describe earlier code.

Slice409 (2026-11-16), bounded code gates PASS: canonical field origins and the selected private
attribute travel in the existing activation bindings and call-input rows of native code and the
walker, separately from Value. CODE locals are no longer backfilled into DATA; local publication,
Work.dirty and PRIM_PUB are removed together. Call19/Walk191. Source16:944 is canonical and verified;
whole02 bootstrap quick passes genuine G1/G2 with9 smoke rows each and fixedpoint14 on exactly that source.
Actual G2 targeted12/0 native/forced/root0/root1 and the private/local Graph triples pass; the one-line
origin mutant exits86 in all four runs. Stage: `build2/codex_fix250generationchain01/sol-m14-field-values-01`;
working G2 bundle `boot-m14-native-private-02/g2`: tool SHAbb7132fe, frontend SHAc8dc8d5a,
runtime production a9d6a398, observe28a0d532, Graph03 SHA879815fe.
[Evidence409](../steps/witnesses/m14-native-private-20261116/notes.md). The M10 struct-call migration,
public-source ambiguity, unified native DATA and direct typed native calls remain OPEN.

Step405 (2026-11-15) retains pending actuals through later argument effects/GC using existing execution roots.
GraphRun admission/whole-argument/invocation and GraphTool success/error cleanup share those lifetime rules.
Graph data/code/scope use graph roots; the WalkPlace slot remains a real place or null.
Source05:935, normal Runtime-call-02 and focused GC witness nf/root0/root1 pass; Graph named/finally/whole
triples pass. The one-span mutant fails122/126 in all four modes;
final index is recorded in [evidence405](../steps/witnesses/m10-pending-actuals-20261115/notes.md).
Unified data binding, six-form execution semantics and private remain OPEN.

Step404's first reader prerequisite (2026-11-15): explicit physical signature headers are shared by
callable and PRIM consumers. Metadata with five fields needs no fake FN role; SOURCE projection stays
in the callable adapter. Implements77/Walk189, no new runtime state. Source02:935 canonical/verified,
normal Tool-native-01/Runtime-native-01 and focused4/0 nf/root0/root1 pass with unchanged actual G2 frontend.
This does not install call tables, select a compiled variant or remove native tracking.
[Evidence404](../steps/witnesses/m14-native-signature-20261115/notes.md). Those remaining steps stay OPEN.

Slice403 (2026-11-15), bounded code gates PASS: calls/return/finally carry the full scalar Value,
including SOURCE/Model and exact ABI storage. Pending values survive cleanup/GC; ABI-proved numeric
results share physical capture for addressing and delivery while retaining the caller's original context.
Live prior namespace rows are existing GC roots. Graph83/Run67/Walk189; no extra result heap or state.
Source12 passed genuine G1/G2 quick smoke9/0 and fixedpoint30. The small final Source14 delivery fix
was built normally as Tool03/Runtime06 with unchanged actual G2 frontend; focused2/0 nf/root0/root1
and Graph finally/named triples pass. Source14:935 canonical/verified; this is not a new Source14 bootstrap.
Stage: `build2/codex_fix250generationchain01/sol-m14-field-values-01`; Tool03 SHAaed079b8,
Runtime06 prod2c56f1f1, observe895850c5, Graph02 SHAa5138237.
[Evidence403](../steps/witnesses/m14-field-values-20261115/notes.md). Documentary package3d0ce661 is pushed.
Computed field consumption, independent locals, compound/formal receiving and the remaining M13/M14 work stay OPEN.

Slice402 (2026-11-15), bounded code gates PASS: raw Structure/pointer-Array index writes use exact physical cells
and the common ValueOwned store. Frozen slot requirements/tables/transfers/emitted preparation and future-machine
write preflight are removed. Physical barriers, current payload interpretation and native reset remain.
Source09:935 canonical; genuine G1/G2 quick smoke9/0, fixedpoint38, actual G2 targeted2/0 and Graph7 triple PASS.
Working G2: `build2/codex_fix250generationchain01/sol-m14-index-01/boot-m14-index-01/g2`;
frontend SHAc9b3a640, Tool SHAe81ecdcb, Graph SHA9185c1a7. [Evidence402](../steps/witnesses/m14-raw-index-20261115/notes.md).
The Astra documentation is accepted as92902ada; final G2 docs/index pass35/14/27/44/615, LF28297.
Unified frames, snapshot/visibility and whole
Array namespace/receiving support remain OPEN. Root is the sole code/test/build writer; work is directly on main.

Slice401 (2026-11-15), bounded code gates PASS: the common mapped copier supports typed overlapping Graph merge.
Receiving-group closure fixes final layouts before Value edges. Root-first place/alias preparation preserves
shared physical CHILDREN slots and reference Value cells. Managed consumers use explicit Graph get_in/put_in.
Source07:934 is frozen/canonical; genuine G1/G2 quick, fixedpoint36, actual G2 targeted5 and Graph6 triple PASS.
Working G2: `build2/codex_fix250generationchain01/sol-m13-overlap-01/boot-m13-overlap-01/g2`;
frontend SHA9bd2a170, Tool SHA1e999065. [Evidence401](../steps/witnesses/m13-overlap-20261115/notes.md).
This does not implement the replacement call-frame model. Next: remove frozen index-slot requirements,
their tables, metadata transfers and emitted preparation under the new M14. Full M11/M13/M14 remain OPEN.


Slice400 (2026-11-15), directly on main: common mapped copier and written DATA fn_data; bounded code gates PASS.
The existing queue finishes complete scalar/reference snapshots; WORD retains physical type/profile and canonical TEXT.
Held F copies are ordinary current parts; explicit fn creates a new callable. Real sub/typed DATA precision, absence,
Model/backedge, names/sharing and cross-arena WORD lifetime pass private and actual G2 native/forced/root0/root1.
Frozen/canonical Source04:934, genuine G1/G2 quick smoke9/0, fixedpoint32, actual G2 targeted5/0 and Graph6 triple PASS.
Working G2: `build2/codex_fix250generationchain01/sol-m13-mapped-data-01/boot-m13-mapped-data-01/g2`;
Tool SHA440a8ef6 and frontend SHAa42f1583. Final docs/index checks are in the [pipeline](../steps/current.md).
Full overlap merge, scalar CODE-own/typed args/results/FFI/Array and M14 cache/flush/native remain OPEN.
[Evidence400](../steps/witnesses/m13-mapped-data-20261115/notes.md). Goal remains ACTIVE.

Slice397 (2026-11-15), directly on main: owned scalar receiving/returns and activation-local scalar places; code gates PASS.
Runtime08/private13 SUITE1/0 covers full ACTIVE SOURCE, exact ABI, context/copy/GC and an escaped formal address
after a real dispatcher/scratch exit. FE07 raw/hosted ordinary-witness05/06 passes native bindings5 and actual
forced counts2/2/1/1/1, precision/store/stable address/caller isolation. The ordinary regression is in full-suite.
Frozen Source28:932 equals the canonical manifest; Tool02 SHA1499e18c is freshly built with WalkValues185.
Genuine G1/G2 quick passes smoke9/0 each and fixedpoint29. Actual G2 targeted6/0, ordinary-witness07 and Graph3 triple PASS.
Working bundle: `build2/codex_fix250generationchain01/sol-m13-scalar-receiving-01/boot-m13-scalar-receiving-01/g2`;
its Tool SHAfc1245d5 and frontend SHA5de49953. G2 render35/14 and fresh docs-check01 PASS35/14/27/44/615,
links/LF28283. The final index is checked before commit; generated semantics and grammar are unchanged.
Typed Run/FFI/Foreign-Array and the shared M14 cache/flush remain OPEN. See [current pipeline](../steps/current.md)
and [evidence397](../steps/witnesses/m13-scalar-receiving-20261115/notes.md).

Slice393 (2026-11-14): bounded code acceptance and docs-check PASS; main after accepted392/b2899ec9.
Working code bundle: `build2/codex_fix250generationchain01/sol-m11-construction-fresh01/boot-m11-declared-facts-01/g2`;
Graph: sibling `graph-m11-declared-facts-g2-01/graph_trans-prod.exe`, SHAecc3d29b.
The bundle's `tool/lmxtool-tool.exe` SHA256 is
`6d51ee2a05395908f03613b3e5e16d8a29151b076e29cc85eb28c08c629eccb4`.
Actual G1/G2 quick (9 smoke each), fixedpoint15, G2 interp23/AFTER22/image48 and legacy2 PASS.
Final Source09:924 changes only the unit oracle after code Source08; G2 Unit08 n/f/root0/root1 and final canonical2 PASS.
Reused private binaries are justified by identical runtime objects/generated programs/libc/backend; no second native build/run.
Render35/14 and fresh docs-check01 PASS35/14/27/44/615, links/LF28263; the final index is checked before commit.
Graph79/Run61/Implements76 expose the borrowed Source interface through the existing worker. Full storage/runtime/ABI
and M11/M13/M14 remain OPEN. See [evidence393](../steps/witnesses/m11-declared-facts-20261114/notes.md).

Current slice391 (2026-11-14; lexical actual-DATA fix, code gates and docs-check PASS), accepted/pushed base390/78041191 on main:
only Run changes. Its private pure projector reuses step_index/occurrence and binding_method for the exact selected fn;
Graph75/Run58, APIs and layouts are unchanged. A numeric index preserves the immediate Frame and does not reinterpret
a selected WORD as an atom/F. Lexical atoms audit pending DATA/CODE scopes, not EXPR; mutable kind6 stays deferred.
Actual F.data is direct kind4 and follows the generic Structure rule, without a field-name exception.
Source03/private48 triple/AFTER39 PASS was interim. Bootstrap01 was stopped after actual F.data pending scopes gave raw4 instead of2.
The new read-only construct_data_scope proves lexical DATA by FN-result owner and exact data identity, including bodyless descriptors.
Actual DATA is not a materialization queue and is not executed; the source blueprint stays untouched.
Runtime03 SHA6a610534/Graph03 SHA7aad957d PASS: method/descriptor now give raw2/2 and data width2/2.
Six sources/five expected files now include construction_paths_owned_data; the combined18-context/31-leaf-oracle probe,
FnData runs2(initial11/bare8/9/held11/current9), runtime refusals3/4 and build4 remain.
Private02:49 triple/negative AFTER39 PASS; the previous43 expected files are unchanged. Whole boot-m11-construction-paths-02
on Source05 PASS: genuine G1/G2, nine smoke rows each; fixedpoint15/verify907/Runtime03==G2driver PASS.
Final frozen Source07:907 SHA329fba48883be5014759e1fc74c4236873286c6050b69567c4ce3206f23ce9c3:
intermediate06 removed extra end markers from two fixtures after bootstrap ended;07 only removed EOF blank lines from six new sources.
Full AFTER2, ten exact generated native/forced programs matching actual G2 case outputs and the build4 control PASS;
fixedpoint03: all15 comparisons/verify907 PASS. Code/compiler inputs are unchanged, with no extra rebuild or whole bootstrap.
The genuine G2 Graph was rebuilt:
SHA0cc869f7c12b9b3d7ae57aec8957602fcfaabe0750759ab9f5a131195f17b5a5. G2 repeat49 triple/negative AFTER39 PASS.
Render35/14 and fresh docs-check01 PASS35/14/27/44/615, links/LF28142; generated content/grammar unchanged, final staged index follows.
Typed/qualified lowering, the future borrowed typed/name/fact bridge to the shared worker and interface admission
M11.7/M13, runtime merge/fromLmx construction and full M11/M14 remain OPEN. See [evidence391](../steps/witnesses/m11-construction-paths-20261114/notes.md).
Work and commits remain directly on main.

Current slice390 (2026-11-14; bounded constructor code acceptance and docs-check passed): explicit Builder P0-fields → owned construction
→ pure preflight; Graph75 fresh-push/Run58 construct. Stored F is an ordinary current value; the next walk creates fresh F,
without transplanting temporary bindings. SOURCE references materialize outside fn args/method DATA; the CODE of every
actually created F, including DATA copies, is visited without rewriting the blueprint. Mutable aliases/FREE/formals/pending
values remain deferred, without fixedpoint/backfill. Native images preserve FN role through the existing map, profiled node role,
fields/parents, without a host pointer. Runtime03 SHA0633c73b/Graph02 SHA1c7ea326, frozen Source05:896 SHAfe85448c:
18 standalone interpreter probes and2 FN-image cases in interp/native/forced PASS; private43 triple/negative AFTER33 PASS.
Whole boot-m11-known-data-01 quick PASS with genuine G1/G2, nine smoke rows each;
fixedpoint15/verify896/privateRuntime03==G2driver PASS. The genuine G2 Graph was rebuilt:
SHA17d12ce77360e99af075fb90967e0b7aef76f94985566a89e49b617d4bfd058a. G2 repeat43 triple/negative AFTER33 PASS on ready binaries.
All code gates390 PASS; render35/14 and fresh docs-check01 PASS35/14/27/44/615, links/LF28087; final index before commit.
Dynamic construction merge/fromLmx, source-known paths/type fields and full M11.7/8/M13/M14 remain OPEN.
See the [390 handoff](../steps/handoff/m11-known-data-references-20261114.md). Work and commits remain directly on main.

Current slice389 (2026-11-14, bounded code acceptance and docs-check passed): Run57 binds CODE declaration sites to existing DATA rows, while bare WORD bindings
are formal-first. Self preserves exact physical occurrences; distinct CODE projects a unique DATA name.
A stable destination token is selected before the RHS and recovers the same row afterwards. Graph74 and C layouts are unchanged.
fn_data retains explicit CODE sites even with same-name formals; existing written DATA prevents auto-add regardless of kind.
The root occurrence regression now yields seen3; ambiguous bare names still refuse3. Seven new paired fixtures,
private36 interpreter/native/forced and negative AFTER18 PASS. Runtime05/Graph02 include the copy-cursor fix.
Frozen Source07:882 SHA58c44120bda44300403dcb057719be1c6395488c694ebe5b4c8c2a4b46355fd6;
Runtime05 SHA92f2ee24a59ff613b0d027666905043294861d3a24fb6459cac652703065d2c0.
Whole boot-m11-place-sites-01 quick PASS: genuine G1/G2, nine smoke rows each; fixedpoint15/verify882 PASS,
including Runtime05==G2driver and retained Graph74/Run57 headers. The rebuilt G2 Graph is
SHAa883ec4cdacc71f49bd3d0437df19542d1f261c8b59d8b55cc65a4bb2d8f4a5b;
code tuple: stage/boot-m11-place-sites-01/g2 + graph-m11-place-sites-g2-01. G2 repeat36 triple/negative AFTER18 PASS.
Normal semantics render PASS35 paired/14 cases; grammar unchanged. Fresh docs-check02 PASS35/14/27/44/615, links/LF28085.
Final index03 and commit/push follow. Full M11.7/8/M13/M14 remain OPEN; next is
[known references in written DATA](../steps/handoff/m11-known-data-references-20261114.md), without DATA autoexecution on step.
See the [slice389 evidence](../steps/witnesses/m11-place-sites-20261114/notes.md).

Current continuation (2026-11-14, slice388; bounded code readiness, G2 repeat20/21; accepted base387/9897c99f): Graph74 reads occurrences
from anonymous [WORD(decimal),WORD(name)] pairs, keeping literal WORD literal, checked size_t and outputs unchanged on refusal.
Run54 raw step/step_place reaches runtime/admission/native without new tags/state/layouts or intern/allocation on literal access.
Builder uses existing P0→expression for compound path/index/exact heads; P0 shares scan_head(main/lookahead) and compact_piece→scan_quoted,
with a local compact-colon fix and unchanged whole-token/global boundaries. These are bounded graph clauses, not a legacy frontend migration.
Final Runtime03 SHA9b1f3ad1e888c52eea53f64608adf544cb62a65ba74e75d7be4c74f8f9483348;
Graph02 SHA91ae4fee480e554bc07f61c7c0e5296d2a40e1b21fb87b7c62434a3ac9cbfdae. New13 triple(8 positive+3 runtime refusal+2 build2;11 expected) PASS.
Private21 initially gave18 PASS/3 FAIL; only outer RHS parentheses changed in two old occurrence goldens, with numbers unchanged.
Eight seed/new/binary full AFTER and nine negative AFTER comparisons PASS(reuse). Aggregate20/21 retains root_occurrence_index runtime3
on seed387/new, expected seen3 unchanged: OPEN common site→existing frame row, no root bypass; M11.7/M14 remain dependent work.
[389 contract clarification](../steps/handoff/m11-place-sites-20261114.md), bounded code acceptance above: CODE declarations select mapped DATA only;
bare WORD reads/stores remain formal-first. Self identity is shared even with a same-name formal; Code over another D uses
a unique canonical name/existing correspondence rather than source-index. fn_own→fn_data retains explicit CODE sites as method own DATA
even with same-name formals; bare/formal/dynamic inputs create no DATA place, and arbitrary supplied D is not extended.
Select a destination token before the RHS and recover its row after the RHS by stable token index, without selecting by name again
or retaining a pointer into reallocating rows. Physical DATA initialization stays unchanged; docs-check389 passed above and full M11/M14 remain OPEN.
Separate preexisting written-DATA `@: pick a` stays raw/step5 even for one reference; fix construction/admission, not selector/duplicates or DATA autoexecution on step(R12).
Frozen Source06:867 SHA19d3d5dc9a5f0ea49a60be7fe38319b32d677a87789bfd2f7e5455769141863d, verify/stage-copy PASS.
Source04 built code,05 added fixtures,06 changed only two old goldens; Source06 code remains unchanged.
Whole boot-m11-selector-encoding-01 passed genuine G1/G2, nine smoke rows each, on existing sol-m11-construction-fresh01/main.
Fixedpoint15 PASS: FE/tool L1/C, driver/observed, retained Graph/Run headers, privateRuntime03==G2driver,
normalized executables, backend and FrozenSource06/verify867. Code tuple:
stage/boot-m11-selector-encoding-01/g2 + graph-m11-selector-encoding-g2-01, G2 Graph
SHA0fcf70f9e9c41f04b2912ce1930cb256bd14afde87c0072a6acd330dd937236c.
G2 repeat21 gave20 PASS/1 FAIL only root_occurrence_index in interp/native/forced; all13 new cases PASS, negative full AFTER9 PASS(reused binaries).
Normal G2 render semantics and docs-check01 PASS35/14/27/44/615, links/LF27962; grammar unchanged.
Final index-check02 PASS, links/LF28021; commit/push388 to main follow.
No all21 PASS or full M11.7/8/M13/M14 claim. [Witness388](../steps/witnesses/m11-selector-encoding-20261114/notes.md);
continue the [main v3 plan](../next_core_tasks_v3.md), goal ACTIVE.

Previous continuation (2026-11-14, slice387; accepted/pushed9897c99fd55408cab3531af809bb885dab5ea85e): Graph73 declaration_view reports default
presence without evaluation; Run54/shared binding separates pure source-known shape from the existing runtime guards.
Source07:843;12 maintained sources and5 expected files were added. Seven build refusals include the BODY exact-header guard regression.
Positive controls give7/7/9,effects0; broad presence check0; chars runtime3 on seed386/new is the prior limitation.
Indirect runtime guard gives5/effects0. The formal/data/pending probe constructs with0/runs with5 on both seed386/new, not result7.
Frozen Source06:843 SHA19dbb3ff5cc94e2c75ea34ce1b0534528babe3495171988d7c2fbf7f400bebde. Fresh stage
P/sol-m11-construction-fresh01 began with no Run headers(False/False). Existing runtime→frontend objects→link passed
whole quick genuine G1/G2, nine smoke rows each; fixedpoint13 including retained Run.h and verify843 PASS.
Code tuple: boot-m11-construction-shape-01/g2; G2 Graph SHAd816ba5c2e71006183d9d9f7f99750487f5dc992b899f7426e7c939a9a2d95f6,
runtime SHAff20e0647b81bee07eb81145bc132f2cd30f402dfacc2eb18fedd30172fc74e9. New11 triple +presence check
(12 sources/5 expected) PASS; broad masks check0; BODY exact-header guard gives build5 on G2. Three indirect-guard full AFTER checks passed using existing binaries.
Initial extended22:21 PASS/1 stale known_assignment failure. Only that source/golden pair was migrated to initialized i1,
before_publish1, checkpoint() before first5/second7, formal @:target Box and current RHS grouping; only this case was rebuilt.
Interp/native/forced PASS; seed386 and G2 full AFTER match the new golden. All22 are accepted through21 reused results
plus the migrated case; no full22 rerun occurred. There is no alias defect: physical cells differ from working locals before publication.
Final Source07:843 SHAcbaac64eb9a44d3cbc338a230499f0f319057bad557628f4c876c9c3be326615 changes only two known_assignment files from06;
code/compiler inputs are unchanged, verify/stage-copy PASS. Whole used06; fixedpoint02 repeated13 clean comparisons/verify843 on07, PASS.
G2 render semantics35 paired/14 cases/both snapshots and docs-check01 PASS35/14/27/44/615, links/LF27906;
grammar unchanged. Final index-check02 PASS, links/LF27961;387 was accepted and pushed as9897c99f, preserving the two foreign files.
Full implements/test/dynamic/path/group contracts,
quoted selector and M11.8/M13/M14 remain OPEN. [Witness387](../steps/witnesses/m11-construction-shape-20261114/notes.md);
continue the [main v3 plan](../next_core_tasks_v3.md), goal ACTIVE.

Previous continuation (2026-11-14, slice386; bounded code acceptance passed, base385/9edf9666): admit_paths applies one local
target(model/candidate) before its existing kind4 gate/used-path checks. Resolver, returned actual and snapshot identity stay unchanged;
there is no recursive unwrap, physical Model lookup, cache/copy/publication. Run53/Graph72 layouts remain unchanged.
Runtime01 SHA075c4f9f/Graph01 SHA7317b6d5 and private10 triple/6 negative full AFTER PASS: snapshot9/9/20,
index7/8/9/NONE1/unused cycle10+self_len3 and refusal4/body0. Frozen Source02:826
SHA59768bbeaeac8be960aff581fb0ccc6164a9f597a161e49ab36b9b7db9d856ac.
Whole bootstrap01 quick passed genuine G1/G2, nine smoke rows each; fixedpoint13/verify826 PASS.
Genuine G2 rebuilt graph-tool SHA908154b9bbcefb94eddf238f0d93248087f171abbec9fee91e396ed1c7c7739e;
G2 repeat10 triple/6 negative full AFTER PASS. Working code tuple: boot-m11-admission-values-01/g2 + graph-m11-admission-values-g2-01.
Render35/14, docs-check35/14/27/44/615, final index02 and diff-check passed;386 was accepted and pushed as713af718.
Static preflight, full implements/test, quoted selector and M11.8/M13/M14 remain OPEN.
[Witness386](../steps/witnesses/m11-admission-values-20261114/notes.md); continue the [main v3 plan](../next_core_tasks_v3.md), goal ACTIVE.

Previous continuation (2026-11-14, slice385; bounded implementation, acceptance passed): generated primitive-profile data and
the common declaration view preserve physical cells and data/receiver pseudoformals; Graph72/Run53 layouts stay unchanged.
Frozen Source05:816 SHAde6f1d57; Graph03/private03 checked quoted7/arity2/escaped8/arity1, and40 private full AFTER checks passed.
Whole bootstrap01 quick built genuine G1/G2, nine smoke rows each; fixedpoint13/verify816 PASS.
Genuine G2 rebuilt graph-tool SHAe742dba04a06366ab8e45ab921f145a7d5b0bac4dc23142600e43093f3114021;
G2 repeat15 in three modes/21 negative full AFTER PASS. The working code tuple is
boot-m11-formal-declarations-01/g2 + graph-m11-formal-declarations-g2-01. Render35/14 and docs-check35/14/27/44/615 passed;
final index02 and diff-check passed;385 was accepted and pushed as9edf9666.
Array runtime and full M11.7/8/M13/M14 remain OPEN; goal ACTIVE.
[Witness385](../steps/witnesses/m11-formal-declarations-20261114/notes.md); continue the [main v3 plan](../next_core_tasks_v3.md).

Previous continuation (2026-11-14, slice383; code acceptance passed): base382 is d0e384c1.
The resolver shares pure query and consuming-read contexts, with caller-local status.
Reading an absent raw fn/sub prepares the reached scope through existing declarations;
the copier/fn_data, source parents, Run53 and Frame ABI are unchanged. Ten pure cases
cover raw-copy bindings, current held state/aliases, explicit fresh construction,
pending/ambiguity/constructor refusals and independent walks (source1/held3 on runs2).
Private34 ran in three modes:32 initial matches and two stale pre380 RHS-wrapper goldens;
Seed382 confirmed all six baseline AFTER checks. Only four parentheses changed, and all102
full AFTER checks on the same binaries plus mutation24/native root trace passed.
Source03:781 is frozen, SHA4a7ed184d976b820d605f14c2e9a33970b16e0dae54c0ae95e83c35d9b5e5604.
Genuine G1/G2 quick, nine smoke rows each, fixedpoint13/verify781 and G2 graph rebuild passed.
G2 repeat34 triple/negative AFTER33/mutation24 and normal render/docs check383 passed:
35/14/27/44/615, links/LF27696 before staging; final index check02 passed LF27737.
The working tuple is383: boot-m11-copy-bindings-01/g2 + graph-m11-copy-bindings-g2-01. M11.5e/7/8, external/computed
CodeBody, native copied callees, M13 and M14 remain OPEN. [Witness383](../steps/witnesses/m11-copy-bindings-20261114/notes.md).

Previous continuation (2026-11-14, slice382; code acceptance passed): base381 is 38cf026c.
The accepted tool/frontend/runtime tuple is boot-m11-codebody-01/g2 with
graph-m11-codebody-g2-01. Run.code_body53 now shares the borrowed body/from/to
view at else/finally boundaries: a sole written group is selected once, while an
already selected body and a remaining inner group are not unwrapped again.
Runtime01/Graph01, five pure cases, private25 in three modes,75 full AFTER checks,
mutation24 and actual native written/computed outer trace passed. Source02 verifies761
inputs, SHA be5db8e3168082a1509b5b035f7d293b0f8ec40a6092c321b247647443e04d7f.
Genuine whole G1/G2 quick passed nine smoke rows each; fixedpoint13/verify761 passed.
G2 rebuilt graph-tool f71df095; repeat25 triple/negative AFTER21/mutation24 and normal render/docs check382 passed:
35/14/27/44/615, links/LF27661 before staging; final index check02 passed LF27695.
External/computed CodeBody, copying live F/data, full M11, M13 and M14 remain OPEN.
[Witness382](../steps/witnesses/m11-codebody-20261114/notes.md). The goal remains ACTIVE.

Previous continuation (2026-11-14, slice 379): acceptance passed in main; commit/push follows.
Base378: 369ded97. The application carrier [headExpr, WORD("()"), actualsLmx] and one head reader
select the live target before actuals; existing binder/admission/ordinary launch preserve named Frames and groups.
Runtime01/graph02 and seven pure cases passed: methods0/5/2/10/calls3, selected107/203/head1/effect1,
ordinarySelf5/given11/quotedfield3; refusals8/5/5/5 occur before actual effects.
All58 cases passed in three modes,174 full AFTER comparisons and mutation24, with previous goldens unchanged.
Source03 verify699, SHA5900418f. Whole bootstrap01 quick built genuine G1/G2, nine smoke rows each;
fixedpoint13 passed. Genuine G2/graph repeated58 cases in three modes, negative AFTER72/mutation24.
Trace confirmed actual native root/choose/change and normal exit; nested Holder.first/second still use the walker.
Two G2 machine probes confirmed the generic diagnostic; typed indirect application remains M11.8 OPEN.
The shared index-text guard preserves exact identifiers with brackets. Normal semantics rendering and docs check
passed:35/14/27/44/615, links and index LF; diff --check is clean.
Code-tested tuple: boot-m11-head-application-01/g2 and graph-m11-head-application-g2-01.
Full M11, stable physical-slot requirements/admission, M13 storage and shared cache/flush/ordinary native M14 remain OPEN.
[Witness379](../steps/witnesses/m11-head-application-20261114/notes.md). The whole goal remains ACTIVE.

Previous continuation (2026-11-14, slice 378): accepted `369ded97`. Common root work frame/block0,
native wrapper completion and forced reuse replace the separate root emitter. Scalar values stand without capture;
discarded AST uses eval_value/emit_operand, computed body bindings use existing metadata/rows. Runtime01/graph01 and five pure cases passed.
Private01 executed 50 cases in three modes; 48 matched old goldens, 2 needed five independently derived k-snapshot updates:
three outside8->5, data_result118->115, computed second892->592; open_result55 stays. Existing 50 binaries were reused.
Additional root_frame_error passed triple; all 51 cases executed in three modes, 153 full AFTER comparisons and mutation24 passed.
finally_body_error/sub_error gained missing full AFTER expectations (root_trace12/seen12); three existing fixture pairs use explicit control Frames.
Source04: 685, SHA-256 b8e7d5a1a3742540b298ac30f0f1c2cc2f72fa776a358d14258ab1bd77e935d4.
Whole bootstrap01 quick passed genuine G1/G2, nine smoke rows each, fixedpoint13/verify685. Genuine G2 rebuilt graph-tool
and repeated 51 cases in three modes, AFTER60/mutation24; runtime01 matches G2.
Render/docs check passed:35/14/27/44/615, links and LF27517; both diff checks are clean, actual native root trace01 passed.
Working tuple: boot-m11-root-frame-01/g2 and graph-m11-root-frame-g2-01. G2 graph SHA-256:
dff1d7202b123be1758e88248960da8ba6f64aed57929729ba8edf453255eed7. Mapped own int local3/address1/direct1 before publication
and formal/free-input address control7 are distinct contracts. Legacy computed-int preallocation remains M13 OPEN;
no row.number address or forced flush closes it. Shared cache/flush/ordinary native M14, path-head calls and full M11 remain OPEN.
[Witness 378](../steps/witnesses/m11-root-frame-20261114/notes.md).

Previous continuation (2026-11-14, slice 377): accepted `04fbf275`. Only lmx_graph_run.lm2 changes in the core:
work_open_parts prepares directly written fn/sub in data/body before work scan; space_declare reuses the existing
scope/raw-source binding. Re-entry preserves method instances and own data: State first1/second2,
leaf_count2/sub_count2/bumped2; separate D/C 32/34, data_count12/code_count22, touch_calls0.
Different raw leaf declarations remain distinct; bare leaf refuses with 3 before the body, before1/after0.
Source02:673; private38 in three modes and AFTER45/mutation24 passed. Whole bootstrap01 quick passed genuine G1/G2,
nine smoke rows each, fixedpoint13/verify673. Genuine G2 rebuilt graph-tool and repeated 38 in three modes,
AFTER45/mutation24; runtime02 matches G2. Normal render/docs check passed:
35/14/27/44/615, links and index LF27467; both diff checks are clean. Source02 SHA-256:
1441737c4cf71b27ab81c4734846f1b30a469326f7146f1dc86c33f74f8e4fa9. Working tuple:
boot-m11-ordinary-nested-01/g2 and graph-m11-ordinary-nested-g2-01. G2 graph SHA-256:
039e29be84a420aa7ace00c0ba6003472bb56146c3fb5a40093aba124d6d2f5a.
Ordinary code still uses the walker; full M11.5г, root-frame, computed ordinary declarations,
M11.7/8 and M13/M14 remain OPEN. [Witness 377](../steps/witnesses/m11-ordinary-nested-20261114/notes.md).

Previous continuation (2026-11-14, slice 376): accepted `9039fa89`. Canonical @:p int
without a candidate now preallocates wrapper8/cell5 before index/typeof/path; required formal8 uses reference-expression
context3 and independent admission without reading signature payload. Nullable/end trailers preserve the primitive;
until keeps its postloop route. Frontend/dump, the shared-map serializer and type-only fields beside computed merge
initializers are aligned. Source04: 669; runtime02/graph03, five pure cases, private36 in three modes,
AFTER42/mutation24 passed. Private GDB trace03 directly reached actual TypeOnly's native physical8 body:
lm_graph_body2 -> lm_graph_method2 -> lmx_call_prim_values, normal exit. Whole bootstrap01 quick passed:
genuine G1/G2, nine smoke rows each, fixedpoint13/verify669. Genuine G2 rebuilt graph-tool and repeated 36
in three modes, AFTER42/mutation24; its runtime is identical to private runtime02. Working tuple:
boot-m11-uninit-reference-01/g2 and graph-m11-uninit-reference-g2-01. Normal render/docs check passed:
35/14/27/44/615, links and index LF27434; both diff checks are clean. G2 direct TypeOnly trace01 also passed.
Source04 SHA-256: de34eb33fb7f603d1ed08c8bf7f69da0c7ffe5cd473d3408f9e770f5e6840daf.
Ordinary Self/Types.data physical5/6/9 native coverage remains M14; full M11.5г/M11.7/8 and M13 remain OPEN.
[Witness and limits](../steps/witnesses/m11-uninit-reference-20261114/notes.md).

Previous continuation (2026-11-14, slice 373): the existing work map binds retained computed raw @
places with a candidate (three fields/int reference, two fields/Structure reference).
Admission does not execute their initializer; a read or head before a working write refuses with 5.
The first write creates the working typed reference and normal flush publishes it;
existing initialized cells and wrappers retain their contract. One resolve_binding selection
and its selected row feed classification and value consumption; local_int uses known_int.
True @:p int without a candidate remains OPEN: kind5 and already allocated wrapper8/cell5 are required.
The unsupported form refuses with 5 explicitly and never masquerades as kind6. An uninit wrapper
is not an initialized flag; checks do not inspect unpromised payload. Runtime02/graph01 passed six pure-interpreter
cases: places41/13/30/23 calls0; read/head5 after before1 calls0; reference/numeric4 calls0;
priority7/8/9/12 calls0. Full bootstrap quick built genuine G1/G2, nine smoke rows each;
thirteen fixed-point checks and 643 inputs passed. Genuine G2/graph repeated twenty-two cases
in three modes, AFTER24 and mutation24. Working tuple: boot-m11-deferred-refs-01/g2 with
graph-m11-deferred-refs-g2-01. Normal rendering and docs check passed: 35/14/27/44/615, links
and LF for 27,317 indexed files; both diff checks are clean.
An independent probe reopened the M8 consumer for @2 with a written one-field Structure; it comes next.
The whole M11.5г, the shared root route
and ordinary Structure native M14 remain OPEN. [Current state](../steps/current.md).

Previous continuation (2026-11-14, slice 372): root/self named-head dispatch uses the shared
resolution and launch mechanism; standalone written anonymous Structures remain values,
without executing their fields or adding surrounding inputs or own places. Explicitly
selected control bodies and consumed operator expressions retain their roles.
The private bundle passed sixteen cases in interp/native/forced, three complete AFTER
comparisons and mutation. Full bootstrap quick built genuine G1/G2, nine smoke rows each;
all thirteen fixed-point checks and 631 canonical inputs passed. Genuine G2 rebuilt the graph
tool: eighteen cases passed in three modes, three complete AFTER comparisons and all twenty-four
mutation checks passed. Working tuple: m11-root-self-01/g2 with graph-m11-root-self-g2-01.
Normal semantics rendering and docs check passed: 35/14/27/44/615, links and LF for 27,273
indexed files. Both diff checks are clean.
Root numeric/reference publication, direct path-head calls and the whole of M11.5г remain
open, followed by 5д–5е, M11.7/8 and M13/M14. [Evidence and limits](../steps/witnesses/m11-root-self-20261114/notes.md).

Previous continuation (2026-11-13, slice 369): supported initialized int/Structure references,
implicit own uninit:T and code @ use the existing work map, snapshots and dirty publication.
Publication keeps slot/wrapper/typed-cell identities and the clean outer snapshot after a nested write.
The model's primitive kind is stored once in the existing row's expected_kind and checked before RHS.
Native shares the preflight/writer and emits a single RHS path for fixed own model places.
Full bootstrap quick built genuine G1/G2, nine smoke rows each. Thirteen fixed-point checks,
614 canonical inputs, nine G2 graph cases in three modes, the full mutation command and six
AFTER comparisons passed. Working tuple: boot-m11-reference-work-01/g2 with
graph-m11-reference-work-g2-01/graph_trans-prod.exe.
Normal semantics rendering and docs check passed, including LF for 27,190 indexed files; diff checks are clean.
Continue to_sol step 3: computed fn/sub, remaining address forms and temporary root merge holders,
then root/self. M11 remains open, as do reference overlap in merge, M13 and M14/flush.
Live/suspended-frame GC roots are an explicit M14 task; normal collection currently follows execution.
[Evidence and limits](../steps/witnesses/m11-reference-work-20261113/notes.md).

Previous continuation (2026-11-13, slice 368): own data runs only its implemented root
declaration receivers in the same frame; later initializers read the published cell.
Ordinary data()/data(D) uses the shared resolve/launch/binder. Constructors prepare written
fn/sub in data and code; unique data methods are read by name and path. All sixteen L1
labels now have an empty body (label:), keeping P0's preserved empty Structure semantics.
Bootstrap quick built genuine G1/G2, nine smoke rows each; thirteen fixed-point checks
and 606 canonical inputs passed. Genuine G2 rebuilt graph-tool; nine cases passed
interp/native/forced. The working tuple is boot-m11-data-roles-01/g2 with
graph-m11-data-roles-g2-01/graph_trans-prod.exe. Normal semantics rendering and docs check
passed, including LF for 27,164 indexed files; diff checks are clean.
Own reference places/merge holders come next (to_sol step 3), then root/self (step 4).
Computed fn/sub in data and indexed repeated methods remain open, as do M11.7/8,
M13/M14/flush. These modes do not establish compatible native copies or arbitrary C native.
[Evidence and limits](../steps/witnesses/m11-data-roles-20261113/notes.md).

Previous continuation (2026-11-13, slice 367): ordinary C no longer selects a
data child as its place model, for either existing launch form. The same body scan
and actual D map supply its frame; a callable retains its own data model.
Normal bootstrap quick G1/G2 passed nine smoke rows each. All thirteen fixed-point
checks and 602 canonical inputs passed. Genuine G2 rebuilt the graph tool; the new
7/17 case and existing code_data passed interp/native/forced, as on the private bundle.
The working tuple is boot-m11-ordinary-model-01/g2 with
graph-m11-ordinary-model-g2-01/graph_trans-prod.exe. Normal semantics rendering and docs check
passed, including LF for 27,149 indexed files; diff checks are clean.
M11 remains open: ordinary data()/data(D) still yield 0/1 instead of 7/2; separating
the data declaration pass from code execution and removing the old root/self paths
come next. M11/test, M13, M14 and flush() remain open.
[Evidence and limits](../steps/witnesses/m11-ordinary-model-20261113/notes.md).

Previous continuation (2026-11-13, slice 366): P0 keeps every written anonymous
Structure, including empty ones, trailers and nested documents, and admits bare head:.
The language migration tool converted 35 reviewed declarations in 24 graph fixtures.
A flat @: p T formal receives a supplied Structure through the existing shared admission.
Parent emission uses its existing temporary labels in order, without persistent IDs.
Bootstrap quick built genuine G1/G2; ordinary quick built G3, with nine smoke rows each.
All thirteen G2/G3 checks and 600 canonical inputs passed. G1/G2 still differed
in output parentheses; the fixed point is G2/G3. Genuine G3 rebuilt the graph tool:
140 parser cases, the new frontend native/forced case, Structure/value and whole_arguments
interp/native/forced all passed. Twelve exact L1/C comparisons of three migrated programs
and the old-P0 refusal on the same new runtime are retained in the witness.
The working tuple is boot-m8-preserve-01/g3 with graph-m8-preserve-g3-01/graph_trans-prod.exe.
Normal semantics/grammar rendering and docs check passed: 35 semantic chapters, 27 grammar sections, 615 imports, links and LF for 27,133 indexed files. M8 is complete. Next is M11's common ordinary-Structure frame,
removing the data-child model and enabling data(...) outside callable code. Legacy
written_form belongs to M11.8; M11/test, M13, M14 and flush() remain open.
[Evidence and limits](../steps/witnesses/m8-preserved-groups-20261113/notes.md).

Previous continuation (2026-11-13, slice 365): written
names and result requirements use one borrowed group reader in fn/sub and
fncall, including native. It neither resolves a name nor changes the graph.
Bootstrap quick built genuine G1/G2 with nine smoke rows each. All thirteen
comparisons and 597 canonical inputs passed. G2 rebuilt the graph tool; nine
values and the existing fn_named_supply/fn_return_forms passed in all three modes.
The working tuple is boot-m8-receiver-groups-01/g2 with
graph-m8-receiver-groups-g2-01/graph_trans-prod.exe. Declaration migration
and the P0 switch remain open.
[Evidence and limits](../steps/witnesses/m8-receiver-groups-20261113/notes.md).

Previous continuation (2026-11-13, slice 364): the clean graph reads written
actuals by the selected formal's contract and the caller's context. Argument
fields do not become names of the caller's frame. Native reads an anonymous
whole operand through the walker's existing live value reader after preflight.
Named scalar groups and grouped alias calls therefore agree in both modes.
Bootstrap quick built genuine G1/G2 with nine smoke rows each. All thirteen
fixed-point checks and 597 canonical inputs passed. G2 rebuilt the graph tool;
all thirteen values, refusal before effects and whole_arguments passed
interp/native/forced, including the three final refusal-state comparisons.
The working bundle is boot-m8-graph-values-02/g2 with
graph-m8-graph-values-g2-01/graph_trans-prod.exe. P0 normalization remains enabled;
consumer contracts, declaration migration and the P0 switch remain M8 work.
[Evidence and limits](../steps/witnesses/m8-graph-values-20261113/notes.md).

Previous continuation (2026-11-13, slice 363): the working frontend
receives written named, positional and mixed fields through the shared whole
binder, including nested Structures. Anonymous source fields retain their code
in the same activation. Bootstrap quick G1/G2, thirteen comparisons, 597 inputs,
five native/forced programs and whole_arguments in three modes passed.
The working bundle is boot-m8-whole-02/g2. [Evidence](../steps/witnesses/m8-whole-fields-20261113/notes.md).

Previous continuation (2026-11-13, slice 362): a written Structure selected as
a formal's data value keeps its original source object, fields and physical
parent. A nested method uses that lexical source; an empty Structure remains
a supplied value. Native and the walker read the same retained literal cell.
The two focused L2 programs passed native/forced root0 in the ordinary G2 suite.
Bootstrap quick built genuine G1/G2; G2 then built G3 through build-generation
quick. Each generation passed nine smoke rows. Thirteen G2/G3 comparisons
confirmed the fixed point and all 597 canonical inputs (source13).
Its verified bundle is boot-m8-values-01/g3 in the current stage;
graph-m8-values-01/graph_trans-prod.exe uses its runtime.
Group normalization remains enabled. General whole-argument selection, declaration
migration and the P0 switch remain open.
[Evidence and continuation](../steps/witnesses/m8-structure-values-20261113/notes.md).
The approved flat Lmx/descriptor work is recorded separately as open
[M13](../next_core_tasks_v3.md#flat-lmx-descriptor); its code is not implemented yet.
The latest M13 target has parent/length/storage, capacity/call-native tables in the arena, variable
arrays, three descriptor addresses and no-argument getters from current data. Explicit native
compilation and sys\endturn are specified at the top and in the main plan. The following dirty/cache
paragraphs are historical requirements superseded by the 2026-11-15 model, not pending coding tasks.

[M14](../next_core_tasks_v3.md#native-structures) adds ordinary Structure native emission through
the existing method/frame mechanism, without data = code. Dirty code/data publication and walker/native
continuation must agree. This dependent execution work remains open; no implementation is claimed here.
M14 separates frame-local working values from a transparent direct-access cache shared by all calls
of one execution. Flush() first publishes the current frame's dirty own locals into shared state, then
pending shared-cache writes into the graph, without publishing or reloading other frames' locals.
Without new changes it writes nothing again. One publication semantics does not require an assignment
journal: native should determine needed writes statically where possible, with dynamic tracking only where needed.
The language receiver remains unimplemented; the internal publication helper is existing groundwork.

Previous continuation (2026-11-13, slice 361): the clean-graph whole-argument
binder maps named fields by name and unnamed fields by their source position.
The existing whole_arguments case now includes two unnamed fields (23) and
a mixed chain (46). `TOOL 0 entry 0 -- graph-same LOG EXPECTED` compares the
AFTER section of an existing run with its expected graph, using the same
comparison as graph-check and performing no compilation or execution.
The parser still normalizes groups. Written Structure values in the working
frontend and general argument-group reception remain M8.2 work.
[Evidence and continuation](../steps/witnesses/m8-argument-fields-20261113/notes.md).

Previous continuation (2026-11-13, slice 360): M8 preparation adds the parser-driven
group census, a borrowed description view in the working frontend, and the L2
group-migrate command for reviewed declaration sites. The census found 24,723
normalizations in 487 tracked .lm2 inputs. The parser still unwraps groups and
rejects bare head:; general whole-argument binding is the next dependency.
[Commands, receipts and limits](../steps/witnesses/m8-preparation-20261113/notes.md).

Bootstrap quick G1/G2 passed nine smoke rows per generation. Frontend/tool L1 and C
are byte-equal between generations; 139 parser cases, whole_arguments in three modes,
and docs check passed. The canonical 597-entry manifest is source08; only the diagnostic
graph command changed after the bootstrap inputs were captured, and it was built by G2.

The census command is `GRAPH 0 entry 0 -- groups ROOT LIST NEW_OUT`. LIST contains
explicit relative input paths, one per line; Mix rows are marked separately.
`TOOL 0 entry 0 -- group-migrate ROOT SITES` applies only reviewed rows of the form
relative-file TAB byte-offset TAB exact-head, ordered by file and offset. It verifies
the written head, colon and group opening before changing A: (fields) to A(fields).
It does not classify declarations by their names. No project declaration is migrated
by slice 360; the command is ready for M8's consumer and source transition.

Previous continuation (2026-11-13, slice 359): Codex integrated the five P0 fixes and
the shared constructor for nested named blocks. The canonical inputs.sha256 now has
597 entries and equals the manifest used for bootstrap quick G1/G2. Both generations
passed the 9-row smoke suite; tool L1/C are byte-equal and executables differ only
by the PE link timestamp. The 139-case parser-suite and 33 focused graph checks passed.
Exact commands, bundles, receipts and limits are in the
[witness](../steps/witnesses/p0-unified-documents-20261113/notes.md).
M8 and the remaining M11 migration are open. This is the transitional bootstrap,
not final L3/L2 self-build acceptance; older dated slice notes below are history.

Current owner (2026-11-09 01:25Z): Opus, the sole writer/build/docs, by Codex's handoff
(CODEX-OPUS-TAKE-WRITER-20261109T0104Z-01); Codex is the instructor and reviewer, Fable is stopped.
Owner on 2026-11-08 (history): Codex, the sole writer/build/docs; Fable and Opus were stopped. The clean-graph migration
uses the existing language-owned build route. The current graph06/tool09/rt05 slice passes 24 interp/native/forced
cases and 10 mutation checks, including a second traversal after a computed declaration is published. Data writes
preserve native; shared code changes clear the affected entries before publication. This is a flat int/reference
slice, not completion of the kernel, Message/mail roots, or §§8/8a. Exact commands, hashes and limits are in
[Codex's continuation](../steps/witnesses/fix309-20261108/codex-continuation.md); the older slice descriptions below
are historical. The current input manifest has 402 entries.

The slice descriptions below keep the names and forms of their day. The norm since the author's decisions of
2026-11-10 and 2026-11-11 is the book ([roles `data` and `code`](../docs/spec/LMX_semantics.en.md#data-code-roles)): the
parts of a callable are `args`, `return`, `data` and `code` (formerly `var` and `body`), the two-argument launch is
`call: data code` (formerly `call: code data`), and several forms the slices describe are withdrawn there. Which
translator reads what is told in the entries of slices 353 and 354 and in [plan M11](../next_core_tasks_v3.md#m11).

The method slice graph10/tool11/rt07 passed 24 execution checks and 18 graph-mutation checks.
Point/take, reordered candidate fields, used-field-only candidates, int defaults and nested calls execute in
interpreter/native/forced modes. Methods keep explicit args/return/var/body Lmx parts; each call owns temporary
argument places. This still supports a single return expression, int results and empty var, not the full call model.
[Commands, receipts and remaining work](../steps/witnesses/clean-call-20261108/notes.md).
graph-check accepts optional EXPECTED-EXIT COUNT INTERPRETER-ANSWER after EXPECTED: the final argument checks the
interpreter's exact diagnostic status (0..6); native/forced process success remains 0 or1.
Since step 21.6 an optional ENTRY, the path of a body such as `Case\run`, follows them as the fourteenth
field, and SOURCE may be several sources joined by `;`; the Graph tool takes the same two in `run SOURCES
[COUNT] [ENTRY]` and `emit|emit-check SOURCES OUT native|forced [COUNT] [ENTRY]`
([evidence](../steps/witnesses/fixture-entry-20261122/notes.md)).

The graph11/tool11/rt08 tuple normalizes supported expressions to nested ordinary Lmx during construction.
Neither execution consumer parses operator precedence. Compound arguments, nested paths and both a(5)/a:5 call forms
pass with the same results: 36 execution cases and 18 mutation checks. General bodies/local places and the remaining
operators, primitives and call forms are still open. [Evidence](../steps/witnesses/clean-expr-20261108/notes.md).

The current graph12/tool11/rt09 tuple preserves the internal pointer and slot on every assignment. The language place
remains `int`, including expression reads and argument admission. Direct initialized storage and indirect storage
without an initializer remain distinct, including mandatory/default signature fields. 21 execution checks and
19 mutation checks passed. The former pre-write refusal was Codex's superseded interpretation; current checks take an
address without reading unpromised bytes. The diagnostic dump is not a full state codec.
[Evidence and remaining work](../steps/witnesses/stable-indirection-20261108/notes.md).

The graph15/tool12/rt12 tuple executes sequential fn bodies with explicit int var. Temporary activation working
values publish only dirty fields, after argument evaluation before calls and on return/error. Native computes
its body using the same working-place/publication boundary; it does not call an interpreter body.
Both a(5)/a:5 invoke a exactly once, formal int writes keep the caller's value, computed var initializers run once,
and failed execution publishes completed own writes. 24 execution checks and19 graph-mutation checks passed.
[Sources, tuple, receipts and limits](../steps/witnesses/working-var-20261108/notes.md).

The current graph18/tool13/rt15 tuple adds body-declared int places to var during construction. All own fields of an
auto-filled var are visible from the body's first line; body initializers still run at their statements. Dynamic int
inputs snapshot the nearest activation before var executes; their writes and local references do not change the source.
Nested methods impose no transitive input requirements. The translator collects method addresses once from the completed
graph, reuses that temporary list for native emission/installation and discards it; no constructor inventory is retained.
30 execution checks and19 graph-mutation checks passed. Control flow, remaining place types, full admission and general
call:code data were still open at that point. [Sources, receipts and limits](../steps/witnesses/body-inputs-20261108/notes.md).

The current graph21/tool15/rt20 slice uses the shared activation map for ordinary Structures and fn with int places. Explicit data
is matched by canonical names, never extended, and receives dirty values at publication. Shorthand selects var;
code=data follows the same dispatch and write path. Ordinary native bodies compute their operations directly.
36 execution checks and19 graph-mutation checks passed. This is still a partial N4 migration; remaining types,
control flow and full admission/conversion are open.
[Current tuple, results and limits](../steps/witnesses/code-data-20261108/notes.md).

The graph24/tool16/rt22 slice implements if/else, while, for and nearest-loop break/continue/redo through the clean graph.
Inline bodies keep the same activation; construction collects their int fields into the shared var, visible from the
first statement. Comparisons, ! and short-circuit &&/|| work in both consumers; native emits direct conditions and jumps.
27 execution checks and19 graph-mutation checks passed.
[Commands, source manifest, receipts and limits](../steps/witnesses/control-flow-20261108/notes.md).

The current graph28/tool17/rt23 adds until in anonymous bodies and named Structures, retaining own fields and var.
It uses ordinary Lmx [until, condition, body]; continue tests the condition, redo repeats the body without testing.
Native graph construction preserves shared cells through a temporary source-address map discarded by the translator.
33 execution checks and19 graph-mutation checks passed. Named transfers, cleanups, remaining types/admission and the
general graph-state codec were still open. [Evidence](../steps/witnesses/post-loop-20261108/notes.md).

The current graph34/tool19/rt26 executes reached finally registrations in reverse order on scope exit, including
return, nearest-loop transfers and supported errors. The return value is held before cleanup; own dirty fields are
published before activation-exit cleanup and again afterwards. A transfer or failure inside a cleanup does not rerun
it and does not omit outer cleanups. Native emits these paths directly; traversal state is not retained in the graph.
42 execution checks and19 graph-mutation checks passed. Named targets, throws/catch, stop/yield, other types and
the complete activation/codec/selfbuild migration remain open. [Current evidence](../steps/witnesses/finally-20261108/notes.md).

The current graph36/tool21/rt28 adds sub through the same clean-graph callable path: args/var/body, with no return
part. Root and nested calls, defaults, explicit code/data, dynamic inputs, fallthrough, bare return and finally use
the shared activation and publication rules. A sub used as a number is refused before argument effects.
42 execution checks, two result-refusal checks and19 graph-mutation checks passed.
[Sources, receipts and limits](../steps/witnesses/sub-calls-20261108/notes.md). This does not complete fm, other
primitive/result types, full admission, exceptions, graph-state operations or §§8/8a.

The current graph40/tool22/rt30 preserves := as ordinary Lmx and writes known int places: root, own/formal,
selected data and nested paths. Bare writes use working values; explicit paths write the graph without refreshing
the working snapshot. Unknown destinations fail before RHS effects. All30 execution and19 graph-mutation checks passed.
[Sources, receipts and limits](../steps/witnesses/known-assignment-20261108/notes.md). Other primitive/reference writes,
named := arguments, full admission and §§8/8a remain open.

The current graph41/tool23/rt31 (Opus, finishing Codex's WIP) supplies named arguments `a := v`: one temporary call
binder checks names, repeats, order and required formals against the selected callee's formal slots before any
argument effect, then evaluates the right operands in the written order and receives each at once; `a(5)` and `a: 5`
stay ordinary calls. All 45 graph fixtures pass interp/native/forced, mutation 11/11 and method-mutation 8/8.
[Sources, receipts and limits](../steps/witnesses/named-arguments-20261109/notes.md). Computed defaults, AXBY with user
conversions, q/z, merge35, other types and §§8/8a remain open.

The current graph42/tool24/rt32 gives the whole argument structure of one Structure: a single positional actual without
effects (a name or a path) whose direct fields name formals of the same kind, every other formal having its default, is
supplied by its fields, otherwise it is the ordinary first argument; one kernel function `lmx_graph_call_single` serves
the interpreter and native. q/z from `s` gives 15, `k(q := s)` 50; 48 graph-check runs × interp/native/forced,
mutation 11/11 and method-mutation 8/8 passed. [Sources, receipts and limits](../steps/witnesses/whole-arguments-20261109/notes.md).
`merge` in the clean graph (example 35), effectful Structure producers and two methods of one name remain open.

The current graph43/tool24/rt33 replaces the field/formal kind check by the common admission of the subset and makes an
empty Structure the empty field chain (a nullary or default-only call); the builder does not yet construct an empty
named Structure. 49 graph-check runs passed. [Sources, receipts and limits](../steps/witnesses/whole-empty-20261109/notes.md).

The current graph44/tool25/rt34 gives `merge` in the clean graph: operands once, left to right, by their general
meaning; one kernel composition `lmx_graph_merge_values` for both consumers with one source → copy map; a head naming a
function is called once and no model field intercepts it. `mytest(merge(mytest\args; (a: int: 5)))` = 35 in all three
modes. 53 graph-check runs passed. [Sources, receipts and limits](../steps/witnesses/clean-merge-20261109/notes.md).

The current graph45/tool26/rt35 makes merged places one place of the copy map, defines a root place by its value
(`pack: merge(...)`, `mytest(pack)` = 35) and builds the interface descriptor `fn: name args return` with an addressable
empty `var` and no body. 58 graph-check runs passed. Tool and graph commands run from a dedicated directory of the
slice (`P/runs/<label>`), never from the repository root. [Sources, receipts and limits](../steps/witnesses/merge-places-20261109/notes.md).

The current graph46/tool26/rt36 writes a repeated supply of a field again in operand order (`merge(M; N; M)\a` = 1).
59 graph-check runs passed. [Sources, receipts and limits](../steps/witnesses/merge-repeat-20261109/notes.md).

The current graph48/tool27/rt37 copies one callable with its needed lexical ancestors (`g: merge(f1)`: `g(1)` = 12 by
the copied `k`, the live `f1(1)` = 15, separate `calls`); the copy has no `native` and runs in the interpreter.
60 graph-check runs passed. [Sources, receipts and limits](../steps/witnesses/merge-callable-20261109/notes.md).

The current graph49/tool28/rt38 keeps the root's name on a one-operand merge copy and makes a new place for a named
Structure or callable a named reference to the same instance: the copy's recursion stays in the copy (`g(3)` = 6),
`h: f1` renames nothing, and a native method body calls such a place through the common run-time resolve/bind/invoke.
63 graph-check runs passed. [Sources, receipts and limits](../steps/witnesses/callable-reference-20261109/notes.md).

The current graph50/tool28/rt38 translates a statement call of a run-time place with several or named actuals
(`g(1; 2)`, `g(b := 7; a := 6)`); a form that is no write refuses only when a place that is no callable is chosen.
65 graph-check runs passed. [Sources, receipts and limits](../steps/witnesses/runtime-statement-20261109/notes.md).

The current graph52/tool29/rt40 builds the clean graph of the production machine module `src/l2src/lmx_schedule.lm2`
(reference formals `@: name T`; the C-door declarations `include:`/`predef:` stand in the root). The machine export from
that graph is the next step. 66 graph-check runs passed.
[Sources, receipts and limits](../steps/witnesses/clean-production-20261109/notes.md).

The current graph58/tool31/rt49 keeps a `fn`/`sub` declaration as written -- the Lmx named `fn` with the arguments
`name`, `args`, `return`, `var`, `body`; every Frame is an Lmx named by its head -- and each traversal (the interpreter,
the translator) creates the function's Structure in its own initially empty namespace, with its own `var` copied from
the written one (the author 2026-11-09). A Structure made by `merge` of a callable is not a function until `fn:` receives
it (slice 333). 67 graph-check runs passed.
[Sources, receipts and limits](../steps/witnesses/fn-traversal-20261109/notes.md).

Historical graph61/tool32/rt51 applied Codex's review of slice 332: the words of the language are recognized by
address; a field of the root is classified, and answers its name, from where the traversal reaches it
(`lmx_graph_space_reach`, in both consumers), so `r: h(3)` after `h: f` defines `r` by the call and `int: seen x`
before `int: x 7` is refused as an unknown name; the `var` of a function is copied through one map keeping its nesting.
This describes that slice; slice 372 removes the root declaration/reach route named here.
70 graph-check runs passed.

The current graph64/tool33/rt53 applies the receiver `fn` to computed arguments where the traversal of the root
reaches it (the author 2026-11-09): `fn: prepared` (a whole prepared Structure) and `fn: new_name merge(f1, f2)` (a
name and a Structure of the parts) create the function with the one constructor; `merge` of functions composes their
parts `args` and `var`, keeping the body of `f1`. 73 graph-check runs passed.
[Sources, receipts and limits](../steps/witnesses/fn-forms-20261109/notes.md).

The current graph72/tool34/rt61 applies Codex's review of slice 333: `merge` composes the Structure parts of any
operands by one rule whatever made them, and the receivers `fn` and `sub` are ordinary signatures of the traversal's
clean namespace, bound by the one binder of a call (by position, by `:=`, by head; each actual received before the
next), so the author's named forms `fn: name := k1; args := ...` and `fn: name: k2; args: ...` create their functions.
79 graph-check runs passed.
[Sources, receipts and limits](../steps/witnesses/fn-binder-20261109/notes.md).

The current graph73/tool34/rt62 names a function by the value of a string literal (`name := "test"` creates `test`,
escapes decoded by the rules of C) and gives one result requirement one value in every written form. 81 graph-check
runs passed. [Sources, receipts and limits](../steps/witnesses/fn-names-20261109/notes.md).

The command `build-frontend-host REPO STAGE BASE FRONTEND RUNTIME-DIR LABEL` (tool35) builds the frontend hosted by the
runtime: the language root `tools/l2trans.lm2` linked with `RUNTIME-DIR/driver.o`, launched as `l2trans-host.exe 0
entry 0 -- ARGS` with the frontend's own arguments after `--`. On the P0 path its output equals the seed frontend's
byte for byte; it is the first step of the frontend reading the clean graph (kernel §11 item 3).
[Sources, receipts and limits](../steps/witnesses/frontend-host-20261109/notes.md). Since tool38 it builds a whole
bundle: `LABEL/l2trans.exe` (the linked program), `LABEL/l1trans.exe`, `LABEL/l2_libc.o` and `LABEL/launch.txt`, which
declares the launch (`0 entry 0 --`) every recipe reads before it runs a frontend.

The current graph75/tool36/rt64 builds a Frame written on a path head, `owner\field: value`, as the unnamed Lmx
[path, value] and writes that field in both consumers, at the root and in a body. 82 graph-check runs passed.
[Sources, receipts and limits](../steps/witnesses/path-heads-20261109/notes.md).

The hosted frontend translates a machine module from its clean graph when its first word is `--graph` (tool37,
fehost02; kernel §11 item 3, step 2): the runtime rt65 differs from rt64 only in `lmx_schedule`'s C, and the smoke row
`cdoor/schedule_machine.lm2` checks its values through the C door. The builder of the clean graph is its own module,
`src/l2src/l2_graph_build.lm2`. [Sources, receipts and limits](../steps/witnesses/graph-machine-20261109/notes.md).

Since tool38 the hosted frontend is the frontend of the chain (kernel §11 item 3, step 3): `build-runtime REPO STAGE
BASE HOSTED-FRONTEND LABEL` needs a hosted bundle, as every runtime translates `lmx_schedule` from its graph, and
`bootstrap`/`build-generation` take the previous generation's hosted frontend, translate the new frontend's objects and
the runtime by it, and link the new frontend with that runtime. `bootstrap quick` from the seed bundle fehost03 built
G1 and G2 one image apart from the link stamps. [Sources, receipts and limits](../steps/witnesses/hosted-chain-20261109/notes.md).

Since tool40 every runtime translates `lmx_clock` from its graph as well (kernel §11 item 3, step 4): the graph path
reads C door types, a function's own places, casts and calls of the C door and of the module's functions, keeping the
lexical order of calls (a value evaluated before a later call is first kept in a local of its type). rt67's objects
equal rt66's byte for byte, and the smoke row `cdoor/clock_machine.lm2` checks the functions through the C door. The
chain starts from the intermediate bundle fehost07, since fehost03 reads none of these forms; `bootstrap quick` from
it built G1 and G2 one image apart from the link stamps. [Sources, receipts and limits](../steps/witnesses/clock-graph-20261109/notes.md).

Since tool42 every runtime translates `lmx_process_deadline` from its graph too (kernel §11 item 3, step 5): a C door
name at a Frame's head takes the role of its C declaration, read through the frontend's existing import of the C door
(a prototype's function or an undeclared name is a call, a struct or fnptr type declares a place). The smoke row
`cdoor/deadline_machine.lm2` checks the functions through the C door. The chain starts from the intermediate bundle
fehost09; `bootstrap quick` from it built G1 and G2 one image apart from the link stamps, their runtimes equal rt68.
[Sources, receipts and limits](../steps/witnesses/door-roles-20261109/notes.md).

Since slice 347 the frontend names every structural Frame it lowers as a write of a place (plan M7, step 1): with
`L2_COLON_WRITES=FILE` in the environment each translation appends its rows to FILE -- the route (machine method, L3
lowering, walker), the kind of the left side, the file, the position and the text of the head. The tool reads such a
census: `TOOL 0 entry 0 -- colon-report CENSUS STAGE SOURCES` counts the sites by route and kind and checks each row
against the text below SOURCES (the stage's files are read there by the same relative path);
`colon-migrate CENSUS STAGE SOURCES` also rewrites the colon of every checked write site into ` :=`. The commands are
the tool's part `tools/migrate.lm2`; a tool that predates the part cannot build the tool of these sources -- a new
part needs one transitional `build-self` of sources that list it and do not call it yet.
[Sources, receipts and limits](../steps/witnesses/colon-census-20261110/notes.md).

Since slice 348 the machine sources -- `src/l2src` and `tools` -- write assignment with `:=` (plan M7, step 3):
`colon-migrate` rewrote 34,113 sites in 101 files, and the generated L1 of a generation is byte for byte the L1 of
the generation before. Three things a census needs beyond one build: `L2_OS_TARGET=win|default` in the environment
names the target the branches of `os` blocks are selected for, so a translation on Windows lowers the `default:`
branches and writes that target's L1 (without the variable the target is the translator's own); the kernel modules
the runtime translates with `--graph` carry no source positions, so their rows come from the same translation
command without the word `--graph`; the sources only a generation build translates are named by a `bootstrap` run
with `L2_COLON_WRITES`. A census of the migrated sources names no write: the four forms `MainLetter: m` of the root
programs are left as written.
[Sources, receipts and limits](../steps/witnesses/colon-migrate-machine-20261111/notes.md).

Since slice 349 the fixtures of `tests` outside `tests/graph` write `:=` too: `colon-migrate` rewrote 1,160 sites
in 103 files by a census of the full list, the small list of a generation build, `tests/smoke-kernel225.tsv` and
the fixtures with `default:` branches translated with `L2_OS_TARGET=default` (a reduced suite list with absolute
paths; its rows are for the other target, so their verdicts are no test). A suite keeps the L1 of every program it
builds at `OUT/<name>-native/p.lm1` and `OUT/<name>-forced/p.lm1`, so two runs are compared program by program:
212 of 220 programs kept their L1 byte for byte, the rest are explained in the receipts. Forms that declare keep the
colon. `tests/native_closure_values.lm2` is translated by no command of the tool and is left as it was.
[Sources, receipts and limits](../steps/witnesses/colon-migrate-fixtures-20261111/notes.md).

Since slice 350 the translator refuses a form with a colon that it would lower as a write of a known place (plan
M7, step 4) -- in the L3 lowering, the walker, the machine path and the machine path from the clean graph; the
message names `:=`. A source that still writes `place: value` no longer translates: `a form with a colon declares
and writes no known place: assign with :=`. The row of `L2_COLON_WRITES` is written before the refusal, so a census
names the one form that stopped the translation; the sources of this repository give no such row. A mutant is built
by editing a source, a manifest with the suffix `m`, `stage-copy` and `build-frontend`; right after the build the
source is put back and the stage is filled from the former manifest, both checked by sha256.
[Sources, receipts and limits](../steps/witnesses/colon-refusal-20261111/notes.md).

Since slice 351 a place is declared only by `receiver: arguments` (plan M9, steps 1-3): the composed form
`name: receiver: value` declares no place by its outer head. Under a head that names nothing it is a Structure with
the tail inside -- `holder: int: time` has the field `holder\time` -- and with a known place it is refused as every
form with a colon is. A Structure with a receiver call inside (`i: int: 5`, `ptr: @: 0`) is not lowered yet: the
translation stops at the call and names the form that declares a place, `int: i 5`. A typed field of a `merge`
operand is written by its receiver, `(int: a 5)`; the name-first `(a: int: 5)` is refused as an operand form that
is not lowered. A program is run outside the suite as the suite runs it -- the commands are in the suite's
`record.txt`: the frontend, `l1trans` with the stage's `src` as the working directory, `gcc -c`, the link with
`driver.o` and `l2_libc.o`, then `p-prod.exe 0 entry <expected exit>`.
[Sources, receipts and limits](../steps/witnesses/composed-form-20261111/notes.md).

Since slice 352 a receiver of a primitive applied to a value stands as a statement of a method or of the root
(plan M9, step 4): `int: 5`, `int: bump()` check the value and keep nothing. A literal the receiver's type cannot
hold is a run-time `convert`, accepted by `catch: convert ()`, not an error of the translation
(`int: 54554878477838734`); a literal no number type holds is still refused by the translation. A function of one
frontend module that another module calls before its definition in the generated C must stand in the module's
export list in `tools/build.lm2`, and a changed list needs a transitional tool (`build-self`) before the bootstrap.
[Sources, receipts and limits](../steps/witnesses/receiver-check-20261111/notes.md).

Since slice 353 the clean graph executes the receivers `call` and `fncall` (plan M10, steps 1-5; the author
2026-11-11): `response := fncall(args data return code)`, `fncall(data return code)`, `fncall(return code)`,
`call(args data code)` and `call(code)` launch the parts they are given (the part `data` was named `var` until
slice 354) -- an addition to declarations and to the
ordinary call, which runs through the same launch (`lmx_graph_launch`, the work frame carries `args`, `body`,
`result`). One-argument `call` runs an ordinary Structure over itself and selects no `data` child; the
two-argument form was `call: code data` until the author's answer to question P6 (2026-11-11): the data stand
before the code, `call: data code`, which the clean graph reads since slice 354. Data is read as a whole: a computed
declaration of its root level is executed before the code, once (the executor's reading M8; the answer Р12 of the
executor later withdrew it as a norm -- a computed initial value is executed on its own line, in the role of code, once;
the change is step 5a of plan M11). The emitted `native` calls the same kernel
launch. The working frontend does not read these forms yet. 109 graph-check rows pass in the three modes.
[Sources, receipts and limits](../steps/witnesses/call-receivers-20261111/notes.md).

Since slice 354 the clean graph reads the part names `data` and `code` and the order `call: data code` in the
interpreter and in the emitted `native` (plan M11, step 4; the author 2026-11-11): the graph-state words, the formal
names in the contracts of the receivers `fn` and `sub`, the interpreter, the builder, the emitter and the fixtures of
`tests/graph` use them; the former `var` and `body` are refused as unknown names, and a `call` written in the former
order is read by the new one, its first operand being the data (the negative fixtures `former_var_part`,
`former_body_part`, `former_var_block`, `former_call_order`). The rest of the rules of 2026-11-11 it does not execute
yet (step 5): it binds the atom of a mention when the declaration is executed, replaces the content at a repeated
declaration, skips the declarations of a Structure in an executed root and prints what an atom points to as nested in
the dump. The working frontend and its fixtures read the former names and order and execute none of the new rules
(step 8). 113 graph-check rows pass in the three modes (339 `PASS`; the full suite of the working frontend: 162 rows,
0 failures). [Plan M11](../next_core_tasks_v3.md#m11);
[sources, receipts and limits](../steps/witnesses/data-code-names-order-20261111/notes.md).

This is the selected repository source root for the existing language-owned
`manifest`, `stage-copy`, `rebuild`, and `bootstrap` route. Keep its relative
layout: `src/l2src/`, `tools/`, and `tests/`. In particular, the full suite's
`../tools/sha256.lm2` extra input is relative to `tests/`; moving that list to
`tests/l2/` without an explicit source change would break its resolution.

The selected package contains 264 inputs (66 source files, 34 tools and
164 tests). Slice303 (the operator `:=`, the author's decisions of 2026-11-07; fable_pc) makes `:=` one operator token of
P0 -- a Frame of its left and its right side flagged `LM_P0_FRAME_ASSIGN`, `a := 5` and `a:=5` one form -- that writes a
place already known through the general assignment path (a local, a formal, a field through a path, the conversion of the
reception, a reference place holding a method: `target := two` without a call of the bare right side, natively and in the
walker's program) and refuses an unknown left side at translation (`:= writes a place already known: its left side is not
one here`, in a method body and in a named Structure's body, no field defined; the places are the declared formals, a
visible own field, a slot, a method-level local and a nested method's host activation, not the hidden input the collection
makes of a free name for `x: v`); in a call's argument Structure `:=` supplies a named argument (`f(a := v)`: the binder
names a formal by that Frame only), while `f(a: 5)` and `f(a(5))` are the ordinary call of a visible callable `a` with a
positional result (NAMED-BINDING-BY-HEAD closed; the `table:` receiver's parts use the same binder in its `by_head` mode); a
`merge` operand written name first, `(a: int: 5)` and `a: int: 5`, is the typed field the declaration form `(int: a 5)` is
(the name-first spelling is withdrawn by the author's decision of 2026-11-10 -- a place is declared only by
`receiver: arguments`; the translators accepted it until slice 351 -- plan step M9, `next_core_tasks_v3.md#m9`).
Fixtures `assign_known`, `assign_unknown_refused`, `assign_in_structure_refused`, `assign_method_name_refused`,
`named_assign_actuals`, `named_assign_unknown_refused`, `named_assign_positional_after_refused`,
`merge_named_field_operand`; five fixtures that asserted the by-head binding moved to `:=`. The whole argument Structure
from one Structure (`mytest(merge(mytest\args; (a: int: 5)))`) is held: the author's decision of 2026-11-07 names the one
error case -- two fitting methods, one with the Structure as its arguments, the other with the full set of its fields --
and no special unfolding (CALL-WHOLE-ARGUMENTS-STRUCTURE), and Codex asked the author how those two methods are written;
303 left the kernel unchanged. The review of 303 added: an exact identifier before `:=` is the same operator in P0 (the
translator's own limit on exact identifiers as statement heads stays, "unsupported body", pinned with its colon control);
`:=` declares nothing in any shape -- `zz := int: 5` is refused in a method, at the root, in a Structure and as a merge
operand, while a known place takes the typed right side by the general admission. Slice304 (the `merge` operand `f\args`,
the author's example `merge(f\args; (a: int: 5))`; fable_pc) reads the args part of a callable as the Structure of its
formals -- one field per formal, in the formals' order, holding the formal's current default; a formal with no current
default holds no value (its slot stays empty, and the operand is admitted only when a later operand of the same merge
writes that field, else refused at the operand -- Codex's review of 304) -- by one kernel function of both executors
(`lmx_callable_args_value`; the walker's primitive `lmx_walk_args_value_map`, both exported from `lmx_walk_values`),
recognized by the common path resolution (the operand's last step is the `args` part of a method,
`lm_compiler_merge_args_callee`) and lowered as the fourth form of a `merge` operand (the result's fields are the typed
fields of the formals' declarations; natively the kernel call before the merge, in the walker's program a PRIM over the
callable's occurrence). `merge(tst\args; (a: int: 5))` reads `a` = 5 and `c` = 3; `merge(tst\args)` alone is refused
since Codex's review of 304 (no later operand writes the required `a`); `tst\args` is not written. Limits: a formal that
is not a number is refused at the operand (`a formal that is not a number is not lowered as a field of the args part
yet`); a path into the args part (`tst\args\c`) is not resolved. The call of the merge result as the whole argument
Structure stays held (above). Fixtures `merge_args_operand`, `merge_args_unfilled_refused`,
`merge_args_computed_default_refused`, `merge_args_model_formal_refused`. Slice305 (CALL-ARGUMENT-ORDER-AXBY, the author's
decision of 2026-11-07; fable_pc) makes the bound call check its names and form against the selected callable before any
actual is evaluated and receive each actual right after its evaluation: the kernel binder in three phases
(`lmx_call_bind_form`, `lmx_call_bind_receive`, `lmx_call_bind_finish`, exported in tools/build.lm2 in place of
`lmx_call_bind_actuals`), the walker's selected call restructured the same way (`lmx_walk_written_names`,
`lmx_walk_selected_form`, `lmx_walk_receive_written`), the native emitter of a bound call in the same three phases; the
fixture `bound_order_axby` (from the probe p301b): the effects run 1323, not 1233, a refusing receiver leaves the later
actual unevaluated, a name the selected callable lacks and a missing input refuse before `touch()` runs. This was the
numeric part of the author's rule; Slice306 (CALL-ENTRY-ADMISSION-ORDER, the rest of it; fable_pc) receives every other
actual by its formal right after its evaluation too: the kernel's `lmx_call_receive_formal` (one function of both executors)
receives a value at a Structure formal as the graph reference (a number or a foreign value is the implicit `convert`) and
admits it against the selected callable's own entry reception by its own record (`lmx_call_formal_reception` finds the
SET_ARG frame of the RECEPTION source in the callable's body; a graph without the model's fields is the implicit
`implements`), and a value that is no number at a number formal by `lmx_walk_value_receive` (the implicit `convert`); the
walker's call through the signature path -- every call of a fn or a sub, static and bound alike
(`lmx_walk_receive_written`) -- and the kernel binder of a native bound call (`lmx_call_bind_receive`) call it before the
next actual runs, and the callee's entry then finds the value admitted. The native emitter binds every call through a callable place by the kernel (the callee is what the place
holds) and no longer emits the declared signature's model admission for a bound call, which read the declared callee's
model off the selected occurrence (`l2_c\parent\parent` of another callable: a kernel INVALID at every bound call with a
Structure formal, native). The fixture `entry_admission_order`: a free name bound to a Shape, a Slim (no `y`) and a number
at `take (Point: p; int: q)`, at `Places\f` holding `g` positionally and by name, at `num_take (int: n; int: q)` and `Nums\f`,
and its address at `ptr_take (@@: pp Point; int: q)` and `Ptrs\f`, each followed by `touch()`: the Shape reads 29 with
`touch()` run once, the Slim is the implicit `implements` and the number the implicit `convert` with `touch()` not run,
in both executors (before: a walker INVALID for a number at a modelled formal of a static call, `touch()` run before the
entry's refusal). Slice307 (CALL-WHOLE-ARGUMENTS-STRUCTURE; the book's whole-arguments rule, the author's decisions of
2026-11-07 and 2026-11-08; fable_pc; two passes, the second after Codex's review): a call with one Structure argument does
not differ from a call with the chain of its fields. The binder marks one actual written by position that may evaluate to a
Structure -- a name, a path, a merge, a call -- as a candidate (`L2ApplicationActuals.whole` 2) and defers the check of the
omitted formals; CHECK decides on the static shape of the actual (`lm_compiler_whole_shape`) and the formals of the selected
callable (`lm_compiler_whole_fields`: every field names a formal of its kind's class, every other formal has a built
default): the fields are the arguments (`whole` 1), or the ordinary positional reading stands with the binder's refusal of a
missing formal; the Structure also fitting the first formal, a Structure formal, by the first part of implements with every
other formal defaulted, is not a question the rule asks: the direct fields that name the formals are the arguments by the
basic rule (the author, 2026-11-08: no search for arguments deeper in the Structure; `whole_direct_fields`: `k (Q: q; int: z 0)`
given `QZ (int: z 5; Q: q)` takes `q` and `z` from `QZ`, no default, 15, and `k(q := QZ)` is 50); the first pass's refusal of
that case as ambiguous and the second pass's hold were my own additions and are withdrawn; the author's case of two really applicable methods
stays unimplemented). A whole call binds in the kernel, in both executors: first the names and the form before the actual is
evaluated (`lmx_call_bind_whole_form`: the codes of the static fields' names against the args part of the callable selected
now and the defaults of the other formals, else the implicit `call` -- natively `l2_wn`/`l2_wfs` before the evaluation, the
walker's WHOLE operand `[whole, payload, names, name*, (formal, witness, occurrence)*]`; a callable held with other formal
names given the result of a producer with a counter is the `call` with the counter still 0, `early_form`), then the actual
evaluated once and the form against the value (`lmx_call_bind_whole`: every named cell a formal, every other formal its
current default), then each formal receives the field of its name as a written actual is received since slices 305-306 (a
number through the route of its type or the implicit `convert`, a graph by the formal's own entry reception; an omitted
formal its default). The merge written in the call itself, the author's canonical `mytest(merge(mytest\args; (a: int: 5)))`,
is 35 in both executors: the translation lifts a `merge` written as a call's actual (the call a statement, or the value of a
declaration, an assignment or a `return`) into a hidden declaration `l2_lift_<method>_<offset>: merge(...)` before the
statement, in the registration round of `lm_compiler_parse_unit` before the owns are collected and the calls bound
(`lm_compiler_merge_lift_walk`; the hidden declaration takes the host's span so that the own is visible from the call), and
from there it is a written `pack: merge(...)`; the operands of such a merge evaluate before the call's form is checked, as a
written `pack`'s do (a native statement's prologue reads the owns before its code, so the hidden declaration cannot be
deferred to the call site -- a bound of the record); a merge in a merge operand, deeper in an expression, in a control
statement or in the actual of a callable held under a bare name is not lifted (the former refusal). The applicability of the
single-argument reading and the admission of Structure fields go by the general projection of the requirements relative to
the Consumer (`lm_compiler_whole_applicable`: the uses of the input selected, the requirement's paths projected into the
candidate), kind-strict at the leaves as the ordinary admission and the executors' entry reception are (the probe
`whole_leaf_convert`: a candidate admitted by the conversion table stopped R0 at run time in both executors -- the table at
nested leaves is a shared remainder). The kernel reads the fields of a value as its named cells (the native layout of a
declared Structure keeps a step cell beside each place). The fixture `whole_arguments` (entry 7, both executors, both roots):
`pack` 35, the inline merge 35, `mytest(a := 5)` 35, `Args (c 4, a 6)` 46 and not written, `Only (a 9)` 39, a Structure field
at a Structure formal 10, a char field at an int formal through the program's receiver once 505, the callable place `Places\f`
10 and the implicit `call` for a callable of other names, `early_form` 28 with `Made\n` 0, the ordinary reading for
`take(Point)`, `take(p := Point)` and a Structure with extra fields. The export lists of the kernel in `tools/build.lm2` count
their names (`bld_kernel_l2`: lmx_implements 73, lmx_walk_values 176). Acceptance of the second pass (candidate a25): the probe p307n on the a25 tuple (tool170e `91da2e20…`, rt170f `b6a65587…`, fe170r `1ff71021…`): 7 rows, 42 PASS, 0 failures, native and forced, both roots; the whole maintained registry on a25 139 rows / 1102 checks / 0 failures; five mutants killed (the walker's and the native names-and-form check before the actual by the forced and the native run, exit 98; the lift and the field applicability in both directions by the translation of the fixtures); whole boot170b 678 s with 0 failures (74 PASS, smoke 0 failures; G0 = the stage's tool170e, the previous frontend the G2 of boot169a); checks 38/0 (rt170f the same bytes as the G2 runtime, fe170r exe-same as the G2 frontend; G2 tool `41fe7cbe…`); the G2 tool's self-test 0 failures; landing 9/0 (manifest `36930663…`, 264 inputs); docs render/verify 3/0; docs check 0 (the repeat docs307c-check after the normalization from the index of the 160 CRLF copies of receipts in the working copy on which the first run failed; the final index checked once more before the commit, receipts in P).
Acceptance of the first pass (ce01c206, candidate a11): the maintained registry 139 rows / 1102 checks / 0 failures, six
mutants killed, whole boot170a 677 s with 0 failures and smoke 9/0, checks 38/0, landing 264 inputs, docs check 0; Codex's
review (CODEX-FABLE-307-REVIEW-20261108094230Z-01) did not accept its closure and asked for the second pass. Slice308 (IDENTIFIER-CODES
in the translator; fable_pc) was STOPPED by the author's directive of 2026-11-08 (relayed by Codex; verbatim in
LMX_blog/2026-11-08.md) before landing: nothing of it is in this package; its candidate a15 is kept as WIP in
steps/witnesses/fix308-20261108 (the patch records/wip308-a15.patch, the receipts). The directive replaces the numeric-codes
direction by a kernel implementation specification first (docs/spec/kernel-implementation.ru.md, .en.md) and a rebuild after it.
The stopped candidate moved the translator's internal comparisons to codes: `LmP0Text`
carries the code of its spelling, the one text boundary is `lm_p0_text_code` (P0 gives a code to every atom and head but a
number, a string and an empty text; an exact identifier in backticks gets the code of its value -- the grammar's exact
identifiers), every text the frontend builds gets its code and a copy carries its source's code (`lm_compiler_text_clone`;
the first candidates computed the copy's code before its bytes were written: the code 0 of NUL bytes on a fresh heap, a
code of garbage on a reused one, found with gdb on a debug twin); `lm_compiler_text_same` compares codes and a spelling
without a code at a comparison is an invariant of the translator (`l2trans: invariant: ...`, exit 3, no byte fallback), the
~900 literal comparisons go through the word table `l2_words` (`LM_W_*`, 129 words filled once through `lmx_ids_code`, the
kernel's 20 first), the implicit throws are the walker's numbers, path segments are read with their codes at the split
(`lm_compiler_seg_text`/`seg_same`/`seg_word`), primitive codes are compared as codes (`lm_compiler_prim_same`, `prim_code`),
the `primitive.description`/`primitive.convert` tables are read by the codes of their cells (`lm_compiler_tbx_code`), the
signature intern stores the codes of the formal and hidden-input names (`l2_it_nc`, `l2_it_hc`), the CLI's machines and
providers are matched by codes; `lmx_ids` is a part of the l2trans and l1trans builds (its own instance per translator
process). The L1 translator and the RESULT tests remain the rest of the transition. Slice302 (an intermediate result of IDENTIFIER-CODES, the author's directive of 2026-11-07; begun by Opus,
finished by fable_pc) represents every identifier the kernel, the walker and an emitted unit execute with by the code of
its spelling: the process service `lmx_ids` (a new machine module, `src/l2src/lmx_ids.lm2`) holds the one pair of
informational tables code -> name and name -> code with one counter, the words of the language get the first codes in the
order of the `LMX_ID_*` constants (the implicit throws 1..7 are `LMX_WALK_NAME_*`); a `LmxSourceName` row binds an
occurrence's address to a code, not to text; an emitted unit turns its spellings into codes once at its load
(`l2_ids_load`, the first statement of its builder, its table `l2_ids`) and from then on writes only `l2_ids[K]` -- the
registration of occurrence names, the place tables `[m, SIZE_MAX, (code, type)...]` without token text, the activation
bindings, the names `l2_bn` of the binder, the selectors of OF/PUT_OF and of the native field place (code, selected
occurrence, prefix, read from the written step at translation) and the throw keys; the kernel and the walker compare codes
(`receiving_head_is` against the constants, `receiving_reference_head` by the mark a reference head's code was given with,
`lmx_implements_same_name`, the activation resolver), a copy carries the code without reading a spelling, the driver and
the observed walk print through `lmx_ids_name`, the recipe's `l1_binds_native` knows a method's name in an emitted L1 by
its code. The fixture `copy_name_codes` kills the mutant that copied an occurrence without its code (the nine earlier rows
over copies did not: a copied data field is still found by its root-head row). The translator's internal comparisons (P0,
scopes, resolve, signature interning, throw keys), the L1 translator, AXBY and the RESULT tests (one spelling in several
units and arenas, shadowing, a copy into another arena without text) remain the rest of the transition; no RESULT is
claimed. Slice301 receives a typed number written by name at a formal of another number type of the callable a call
selected when it ran by the program's direct receiver of that pair: the call site resolves the routes as a static
reception in that caller resolves them (natively arrays handed to `lmx_call_bind_actuals`, walked pairs after the
payload of the NAMED operand), and the one kernel reception of both binders, `lmx_walk_receive_selected`, reads only the
route of the selected formal's type and calls the receiver before the body -- its refusal, and a pair without a route,
is the implicit `convert`. The author decided on 2026-11-07 that a call's names and form are checked before its arguments
and each argument is received at once (AXBY); the bound call does that for the form and the numbers since slice305
(CALL-ARGUMENT-ORDER-AXBY in part; the admission of every other value right after its actual is the required rest,
CALL-ENTRY-ADMISSION-ORDER, for the static and the bound call alike), and since slice302 it finds the selected
formal by the code of the written name (IDENTIFIER-CODES, the rest of the transition open); slice301 is an intermediate
result and claims no named call of the required architecture. Slice300 takes a pair the conversion table has no row of by the same unavailable route, and a single-field
repeat (`int: z 5; char: z`) checks its place where it is reached in both executors: the kernel's reception of a zero of
the written type at the place's type -- an unavailable route is the implicit `convert`, an available receiver passes
without being called, the place is never written; Codex's review of 299 narrowed slice299's claim (its single-field
repeat passed unconditionally). Slice299 receives a number of another type whose conversion row names a receiver the program does not
define by an unavailable route: in language code the translation admits it and the reached reception is the implicit
`convert` in both executors (natively the source is packed and received by the kernel's `lmx_walk_value_receive`; the
walker evaluates the value as its own type) -- a write, an argument, a result, a declaration, an L3 INDEX index, a path
write and a repeat leave the place's old value, a reception in a branch that does not run raises nothing, and a method
with such a reception is on the status channel. A machine function keeps the static refusal. The refused rows of slices
289 and 297 became `index_numeric_unavailable` and `var_own_repeat_unavailable`; `numeric_unavailable_route` is new.
Slice298 reads the named actuals of a path call of the unit's own fn place, `node\f0(x: 3; y: 4)`, as
labels: the collection of hidden inputs resolves a call's head with its method current, as the binding pass does, so the
labels no longer become hidden inputs of the caller (R0 had stopped in both executors). Slice297 carries a literal a call writes by name contextual to the formal of its name in the callable
the call selects, in both executors: that formal receives it, and a contextual literal outside a number place's type
is the implicit `convert` (300 at a char formal), never a silent truncation; a negated literal is negated in its C99
type (no U: an int; U: its unsigned type). A repeated declaration of another number type gives its candidate, formed
by the written receiver, to the known place by the ordinary numeric reception (the conversion table's receiver, else
the ordinary refusal of a conversion without its receiver); a single-field repeat checks the place and writes
nothing, and no longer gets a slot. Repeats of references, Structures and arrays keep the refusal
(REPEATED-DECL-OTHER-KINDS); a typed value bound by name to a selected formal of another type is still the implicit
`convert` (CALLABLE-PLACE-TYPED-RECEPTION).

Slice296 lets a head that no formal, no visible outer value and no established free input binds
define a named Structure with a name as its written content too (`x: j`) -- in a method, at the unit's and a
part's root and inside a named Structure -- as a literal or an expression already did; the refusal `an unknown
head needs a Structure body` was a limit, and the last "is the head a Structure" question of a declaration now
goes through slice 290's guard. `return: x` of such a Structure from an int fn is refused by the general rule.

Slice295 gives a declaration that an inline statement of a fn or sub body holds -- in an `if`, an
`else`, a `while`, a `for`, an anonymous body, at any depth -- the activation's one place of its name, in the
method's var: the depth shadows nothing, another declaration of the name is that place again (another written
type is refused where it is written), and under explicit data the place is a requirement the call's admission
checks before the body. A catch keeps its own host. Machine functions, the file's root and `fm` keep their
nested hosts for now (MACHINE-NO-SHADOW, ROOT-FILE-INLINE-DATA, VAR-OWN-NESTED-AND-REFERENCE).

Slice294 binds what a call writes to the formals of the callable it selected before its
actuals: a positional actual the formal of its ordinal, a named one the formal of its own name -- never the
formal the place's or callable formal's declared signature puts there -- and a formal no written actual binds
takes the selected callable's default; a name the selected callable has no formal of is the call's implicit
`call`. One kernel binder serves the walker's frame and native calls (`lmx_callable_bind_prefix`, reached by
`lmx_call_bind_actuals`, exported in tools/build.lm2, so a new G0); a formal the call omits has no frame slot.

Slice293 takes a formal's written default when a call gives no argument for it: a literal of
the formal's own primitive type is its current default, a cell in its args entry, and a call takes the
default of the callable it selected -- by position or by name, through a callable place, by the `call`
receiver or through a callable formal; a supplied argument (zero too) is taken as before and never becomes
the default, and a caller's same-named value is no argument. One kernel function reads it for both
executors (`lmx_call_formal_default`, exported in tools/build.lm2, so a new G0). A default written in
another form is not built.

Slice292 lays the own fields a `fn` or `sub` body declares out in its var part, one place
each after the written var's fields; their statements and initializers stay in the body and run when
reached, and a read before the declaration stays a hidden input (`m\var\a` reads and writes the place,
`m\body\a` is refused). Native code reaches a var place through the selected data, as the walker does,
so `call: m D` writes D's fields.

Slice291 passes every word of a list line to its command (slice290 split a line into nine
words and dropped the rest without a refusal), and the full list `tests/full-suite.tsv` holds every
landed fixture through slice290: 101 rows.

Slice290 makes a field of a program part's root the lexical source of a hidden input in both
executors: a method of the part called from outside the part takes its free name from the dynamic input
first, then from the part root's field. Native code types the absent input's place by the selected
default, as the walker's ARG does; the walker holds at the entry also the source of an input the body only
writes, as native code does. A bare write changes only the activation's value; `node\x` writes the root's
field. A head with no binding and no earlier read written with a name tail (`h: v`) is now refused at the
tail instead of overflowing the translator's stack. The tool runs a list of its own commands: `checks LIST`
runs every line, `steps LIST` ends at the first failure; each line's output is followed by
`CHECK <exit> <words>`, the list by `CHECKS <lines> lines, <failed> failed`.

Slice289 receives an index of another numeric type at that L3 INDEX by the ordinary numeric
reception: the index's type does not choose the route, CHECK admits the reception as at an Array level,
and native and walked code call the program's converter (`lm_stg_convert_int_size_t` for an `int`), whose
refusal is the implicit `convert` before the place is selected; a program without it is refused at
translation. No program here defines converters: the tools' methods are a machine library (genuine L2),
and the tool parts that L3 programs use (`tools/text.lm2` in the self-test's child, `tools/sha256.lm2` in
`tests/sha/sha256_vectors.lm2`) index by `size_t`.

Slice288 checks the same L3 INDEX in native code: the place is selected by
`lmx_walk_value_index_place` over the pointer's current value, the index received as `size_t`, and an
index out of the place's interval or an overflow is the implicit `interpreter`; read, write and `@` are
the walker's, under one predicate (`lm_compiler_index_l3_path`). `tests/sha/sha256_vectors.lm2` counts
with `size_t: i`.

Slice287 makes the index of a machine pointer held by an own field or a formal the
L3 INDEX of slice271 in walked code too: ELEM, or ELEMPUT for a store, over the place's value,
the index received as `size_t`. A walked root with `px[0U]` no longer fails at run time, and such
methods are walked under `--walk-methods`. What the route does not take (a C ABI member, a machine
local, a C constant, a `void` or foreign pointee, an index that reaches `size_t` only by a conversion)
keeps the native-only machine path: a limit of the implementation, not a genuine L2 operation (corrected
by slice288).

Slice286 gives a callable's place its declaration: the callable its definition put there.
Every write there, by any path, is admitted against it before anything changes; a fn or sub of
another signature, result or declared throws is the implicit `implements`, in native and walked code
alike, and the old callable still answers.

Slice285 makes a `sub` one Structure of the parts `args`, `var` and `body`, as a `fn` is
with its return part: a short call's data is its var, and a sub with an own field can be called in
every form.

Slice284 makes a separator the end of an operand: `add(x, \px)` and `two(x, -y)` are
two actuals, and `@: p T \q` is the path in any spacing, whatever `T` holds; a requirement and a
dereference are written `@: p T, \q`.

Slice283 reads a path below a callable's place by name over the callable standing
there, a value in that place takes the selected call's admission (a missing place is the implicit
`call`), a reached write into an immutable value is the implicit `interpreter`, and `Box\k: (int:
a 8)` is the two acts a simple head has.

Slice282 makes `@: Box\f two` the write of a place through a path: it calls nothing,
for a callable, a Structure and a reference field, with null and `Model: value`. `@: x a\b` holds
what the path reads, its leaf being the requirement, and `got: var\i` with a declared `got` takes the
value at run time. A callable place takes what a named method reference takes.

Slice281 writes a declared reference field by the store a Structure field uses:
`Holder\p: X` asks of the value what the place's known Consumers read, a refusal keeps the old
value and the field keeps its cell. A path stopping at a reference no longer asks all of its
Structure. A received letter stays on the route of its payload.

Slice280 admits a value to a slot by what the known Consumers of that place
read: a field nobody reads is not asked of the value, a value lacking a read field refuses at
the write and the old value stays. An unknown use takes nothing from what is known and asks
nothing itself. A write through a head path reads nothing that stood there, so a null in the
field does not refuse it, and a walked `NullBox\k: 0` stores its one present cell. A candidate
read from a slot refuses by a named `implements`, not by an invariant.

Slice279 keeps a written form as the source occurrence of its head: the
definition stands at that occurrence with its fields, `S\[1]t\x` reads and writes them through
a static path, a free path, a model, `node\[N]` and a `merge` copy, and the assignment after
it is no occurrence. The role is on the nodes, not in a spelling, so `l2_written_N` is an
ordinary name of a program.

Slice278 makes a written Structure two acts: the definition stays in the body
and reaching the line assigns a reference to it to the place of its head after the
admission, with no copy and no merge. `t: (int: x 2); t: (int: x 5)` works in a method, in a
named Structure, at the root, at a formal and for `var:`; a rebinding changes the place,
not the body. A short `call: code` over two root heads `var:` is the implicit `call`. An
immutable value passes to a formal of its model's ordinary type.

Slice277 assigns a Structure through a path and through an evaluated holder:
the tail is given to the place after the admission and nothing that stood there runs, a
refusal keeps the old value. `Outer\Model()` and `Outer\Model: ()` give the place one
empty Structure, a bare read does not run it and `call:` does. `First: @: First: 0` is a
present null of the place. A map step with no record receives only the edge it uses.

Slice276 counts the root heads of a Structure in a registry beside its place
names. A repeated head makes no second field: a bare name at two or more heads refuses
on every route, and `s\[N]field` selects a source occurrence and reads what stands in
its slot now. A map step tells no pair, an unfilled edge and a negative answer apart,
and composes the records already made before any new admission.

Slice275 gives a place one map: a named root and a nested field declare a
layout on their slot, and a Structure of another layout admitted there is read, written,
addressed and published through the map of the admitted pair, at any depth. All writers
of a slot use one rebinding, and its refusal is the statement's implicit throw.

Slice274 makes a write drop only the native words it really touches. A
generated word holds no named Structure, named Array or callable: it reads such a
slot when it runs and calls a callable through that callable's own word, so replacing
one is data and keeps every word. A write of code drops the words of the code that holds
the place, not of code that only refers to its holder. A word over a machine operation
cannot be dropped, so such a write is the implicit `interpreter` before it changes the
graph or a word. A slot holding a Structure holds the node itself in both executors.

Slice273 makes a C pointer parameter receive a free value by its own
contract: a leaf the kernel has a type for is judged by the actual pointee, another
C type by the pointer code the value carries, and only a `void` leaf is opaque. A
wrong pointer is `convert` before the call; a null, a void pointer and an explicit
cast pass.

Slice272 gives a free value its remaining known consumers. A C call
with a declaration in a predef document takes it as an actual and gives its
declared result beside it; cast, `c.sizeof`, index and `length` read the actual
value. A field selected by name from a free holder is written after the ordinary
admission: a Structure against the model the slot declares, `implements` when it
does not fit and the slot keeps its value; a number is `convert`, the literal 0 a
present null; a slot holding a Structure or an Array directly is rebound by a
value of the same kind. Native and walker share `lmx_walk_value_field_store`.

Slice271 keeps a written INDEX on a held free value until the
reached operation. Native and walker select its actual place through the one
kernel operation `lmx_walk_value_index_place`: an Array uses its descriptor's
metadata, a machine pointer uses the same actual classification as DEREF. Read,
write and `@` consume the selected place, and the index is an ordinary `size_t`
receive. An own Array is an ordinary activation binding, so a callee's free name
reaches its caller's Array even when the caller never reads it.

Slice270 binds ordinary written data declarations to existing
physical source cells. The reserved var input starts as selected data;
ordinary assignment replaces that same binding, and subsequent explicit
paths follow its current reference. A distinct data/var field and held
bare fields stay separate. Structure assignment does not execute its body.

Native and walker share actual named-place selection, reception and store.
A consumed numeric receiver uses one prepared expression and the common
runtime value receiver. There is no separate var parser or hidden graph.

The whole quick bootstrap took 1155.00 seconds; G1 and G2 each passed 9 smoke
rows. G2 passed 68 focused rows and the 85 rows of the full list. All 218
published source hashes equal the frozen tested input byte for byte. The 248
generation inventories are identical: 245 raw-equal files and 3 PE files
differing only in link metadata. The runtime objects equal slice286's G2 runtime.
[Sources and checks](../steps/witnesses/fix287-20261106/notes.md).

| Artifact | SHA-256 |
| --- | --- |
| Input list | `6e31cd27e3d105cd326c122b738d019480e8e23b79646bd90cbeca5c63776840` |
| Input manifest | `4314254336205dfd382f17ccbd96a1a212a84a5bb8c3348fdb2826f0fa341fc5` |
| Working tool | `3ffac1a49ddc133799bf13bd63f766e3ffb6c2de383825b815be7c3214161792` |
| G2 frontend | `8e415dadbf1e2e6bc14e8551d342719fed0ab999f526ebdfc2b8af28a8e1c4bb` |
| Production runtime | `2cab6a2717653d4e89f87fb977ce61e75bf60b6c406917ddf4cde8c2d4f66b9a` |
| Observation runtime | `47f74b3b39de2cd98aa1103d515b511840035df6e90247c776ce9e8b5b2d43cf` |

[Slice 270](../steps/witnesses/fix270-20261103/notes.md) contained 184 inputs,
manifest `B9AF771A…`, tested on the frozen `E4D1E376…`: 182 files raw-equal,
l2_driver.lm2 with its CRLF endings normalized to LF, l2_frontend_views.lm2
without one extra blank line at EOF. Its working tool is `2E936543…`.

[Slice 268](../steps/witnesses/fix268-20261103/notes.md) supplied typed-native
bitwise/shift guards and the common implicit status return.

[Slice 266](../steps/witnesses/fix266-20261103/notes.md) preserves absent data
for an ordinary unary call with no var and admits required data fields
before dispatch. Slice270 reconciles that earlier private candidate with the exact author rule.

[Slice 265](../steps/witnesses/fix265-20261103/notes.md) collected the declared-place interface independently of direct call sites.

[Slice 264](../steps/witnesses/fix264-20261103/notes.md) contained 178 inputs and introduced admission of the actual code/data pair at Structure calls.

[Slice 263](../steps/witnesses/fix263-20261103/notes.md) contained 173 inputs,
manifest `48951CA2…`, and established the shared dispatch of unary Structure calls.

The preceding packages were [slice 262](../steps/witnesses/fix262-20261102/notes.md)
(170 inputs, manifest `A148F03F…`) and [slice 261](../steps/witnesses/fix261-20261102/notes.md)
(167 inputs, manifest `CB155E7E…`).

The previous packages: boot122a is slice260 (manifest `8F34D77F…`; 6 files
over boot121a and one new fixture); boot121a is slice259 (manifest `BBCCB259…`; 6 files
over boot120a and one new fixture); boot120a is slice258 (manifest `55C1CC2D…`; 7 files
over boot119a and one new fixture); boot119a is slice257 (manifest `900AB284…`; 4 files
over boot118a and one new fixture); boot118a is slice256 (manifest `1016F41D…`; 4 files
over boot117a and one new fixture); boot117a is slice255 (manifest `FC9659DF…`; 10 files
over boot116c and one new fixture); boot116c is slice254 (manifest `DC4E8C62…`; 9 files
over boot115f and one new fixture); boot115f is slice253 (manifest `48F66AF0…`; 19 files
over boot114, the input list unchanged); boot114 is slice252 (manifest `FE3FDA29…`; 6 files
over boot112 — tp113 and tp114), boot112 is slice251 (manifest `7FA43F9E…`; 15 files
over boot89 — 9 inherited from full100, 8 of tp112), boot89 is
[slice246](../steps/witnesses/fix246-20261031/notes.md)
(its tested source [slice245](../steps/witnesses/fix245-20261031/notes.md));
the original unchanged publication is [slice239](../steps/witnesses/fix239-20261029/notes.md);
candidate48 and its FULL48 run are [slice240](../steps/witnesses/fix240-20261029/notes.md)
and [slice241](../steps/witnesses/fix241-20261029/notes.md).

## Normal source selection

Choose an explicit working G0 tool and its matching previous frontend,
backend and libc tuple; retain their provenance. Since slice 339 the previous
frontend is a frontend hosted by the runtime: its bundle directory holds
`l2trans.exe` with its launch declared in `launch.txt`, `l1trans.exe` and
`l2_libc.o` (`build-frontend-host` makes one). Run each language CLI in a
fresh separate working directory, never the repository or source root.
STAGE is a new empty output root; do not prefill generated headers or bodies.
Using absolute substituted paths, the existing commands are:

```text
TOOL 0 entry 0 -- verify REPO/selfbuild/inputs.sha256 REPO/selfbuild
TOOL 0 entry 0 -- stage-copy REPO/selfbuild/inputs.sha256 REPO/selfbuild STAGE
TOOL 0 entry 0 -- bootstrap quick REPO STAGE BASE PREVIOUS_FRONTEND LABEL STAGE/tests/smoke-kernel225.tsv
TOOL 0 entry 0 -- bootstrap full REPO STAGE BASE PREVIOUS_FRONTEND OTHER_LABEL STAGE/tests/smoke-kernel225.tsv STAGE/tests/full-suite.tsv
TOOL 0 entry 0 -- checks LIST
TOOL 0 entry 0 -- steps LIST
```

`checks` and `steps` (slice290) run the lines of LIST, each one command of this tool with its words
separated by tabs, in order; `checks` runs every line, `steps` ends at the first command that answers
other than 0. A list that names `checks` or `steps` is refused. Every word of a line reaches its
command, however many (slice291).

Quick and full are separate requested modes, not an instruction to run both
automatically. One invocation of either builds/tests G1 and then G2 using the
actual G1 tool, promoting both. Normal generation reads staged inputs;
missing generation is a failure, not permission to reuse the older repository
headers or a cached object. Generated headers come before their consumers: the
runtime step writes the kernel's generated L1 and C headers that the smoke
list and the tool then read. The source package is authoritative; older
`dev/l2src_sandbox/`, `tools/l2/inputs/` selections and PS/Python gates are
historical inputs/routes, not an alternative fallback for this route.

boot163a selected, under the ignored `build2/codex_fix250generationchain01/`:
G0 `cold-boot162a/quick162a/lmxtool.exe` (`C6DEABF9…`, the working tool of
slice300; this package's tools/build.lm2 is unchanged), previous frontend
`cold-boot162a/quick162a/g2/frontend/l2trans.exe` (`089896A8…`, the G2
frontend of slice300) with its adjacent backend (`F6E31A5E…`) and libc
(`AF9FDAE3…`), and BASE `cold-candidate48/full48/g2/frontend`. Its promoted
working tool is `cold-boot163a/quick163a/lmxtool.exe` (`3AC5C8BA…`), the G2
tool, with `working-bundle.sha256` equal to the G2 bundle.

## Current acceptance boundary

boot163a passed whole QUICK on these bytes from a fresh source-only stage
(2026-11-07, 12:54:36–13:16:46Z, 1330 s): `BOOTSTRAP quick 0 failures`. G0
built and tested G1 (frontend, runtime, the 9-row smoke list with 0 failures,
tool) and promoted it; the actual G1 tool built and tested G2 the same way,
and G2 was promoted. Every program of the smoke list runs the driver's
start-up self-check of the code links on a private arena before its own main.
Quick runs neither the full list, the OS walk witness nor the self-test, and
does not compare the generations. The comparison ran after it as one list of
the previous working tool's own commands (`checks`): the stage against its manifest, every
producer record closed on its files and free of script hosts, G1 against G2
(`exe-same` for the three executables, which differ only in the PE link stamp,
`same` for libc, the runtime objects, the tool's L1 and C and the consumed
inputs), the working tool and bundle against G2, the runtime the candidate ran on (slice301's
runtime built from the changed kernel) against G2's runtime objects (byte-equal), and the candidate frontend
against G2 (`exe-same`). The whole full list ran on that candidate (113 rows, 0 failures) and the G2 tool's
self-test on G2; FULL has not run on these bytes. That comparison is its own evidence, not a reproducibility
gate. The draft79 line's open items (V63, the split-pointer place, the bare
return) are not closed by this result.

Publishing these bytes removes their sole residence in ignored WIP. It does
not by itself provide a clean-clone platform G0, prove every consumed include
or close S8.6, the clean/native/admission/source-profile debts, or the mail
API. Those remain the current [plan](../next_core_tasks_v3.md) and
[handoff](../to_opus.md).
