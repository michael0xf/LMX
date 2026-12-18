# Adapter acceptance: prepared sources and unexecuted cases

**No runtime execution has occurred.** The real kernel and its call-phase provider are not in this archive. All 31 current specification cases, the separate integration gate PA01 and the eight reentry/cleanup observations remain `NOT_RUN` for the three required execution directions. Source probes and text checks do not change that status.

Use [the current semantics A01–A20](../../../LMX_semantics.en.md#adapter-observations) and [B01–B11](../../../LMX_semantics.en.md#uncurry-observations) as the oracle. The shared operand DATA fragment and the explicit priorities are specified in [the publication contract](../PUBLICATION_CONTRACT.md#prepared-operand-data); current names, types and source forms prevail.

## Prepared concrete probes

[adapter_semantics.lmx](adapter_semantics.lmx) defines `FxAdapterExamples\run()`. Program execution begins with ordinary L3 Thread R0, without DATA or user actuals. After the current assembled receiver definitions and this fixture are available through the normal graph/source mechanism, already running root code or a reached message handler invokes `FxAdapterExamples\run()` as an ordinary operation. Selecting this method does not replace R0 startup. The archive does not invent a kernel CLI command or claim a fixture command was executed.

| Observations | Concrete source behavior |
| --- | --- |
| A01/A02 | Own default 7 wins over caller x=50; explicit 0 overrides; a later call still uses 7 |
| A05/A06/A07 | Unused optional uninit and computed default remain unread; construction/signature inspection has no effect; actual demand runs the default; explicit actual suppresses it |
| A08 | One partial called from x=11 and x=22 contexts follows each current context |
| A09, partial coverage | An unmarked receiver input keeps its own default and accepts an explicit actual |
| A11 | Captured x=5 remains available to default y=x+1 despite public removal of x |
| A16, partial coverage | Once miss/hits execute target once; an effectful explicit actual runs on hit; omitted unused default stays untouched |
| A17 | Guard's predicate reads its first input; the second target default is not forced |
| A18 | Passive trace receives enter/return snapshots with the second input absent and unready, without evaluating it |
| A19, partial coverage | Memo keys reflect different current autofill values; repeat of the first value hits only its own entry |
| B01/B02/B04 | No factory stage execution; exact callable-signature return; different inputs choose different next callable values; omitted flat positions retain reached stage defaults |
| B05, partial coverage | N=0 and N=1 stop correctly; the existing mixed generic fixture supplies larger finite arities |
| B06, partial coverage | Final callable is returned and is invoked only by an explicit later source call |
| B09, partial coverage | Prepared input values give the stated number/order of stage calls |

All probes use ordinary typed inputs; the counters are observation tools, not an int-only adapter implementation. The exact intermediate callable result is `@FxAdapterNextSignature`, using the current prefix pointer-type notation.

## Still to instantiate in the actual harness

The JSON records every original required case, not only those for which a positive source probe has been drafted. In particular, kernel integration must supply negative selection tests without pretending that an ordinary refusal is a declared catchable exception, and cover:

- A02's nil/null/empty/uninit distinctions; A03 and A04 selection versus reached required; receiving dynamic enabled/absent with unmarked read callers, dynamic-marked versus unmarked caller write targets, and unchanged ordinary place/forwarding chains.
- `node` and nested default identity, declaration-form actuals with associated bodies, actual label aliases, duplicate/excess/name and expression-grouping checks before effects.
- Once failure/retry/reentrancy paths, memo failure/no insertion and mutable-key policy, mixed pointer depth and dense-array prefixes, full prefix and invalid prefix.
- Structure-model next stages, long mixed chains, final primitive/Structure/void, wrong reached stage/input/result, named and implicit failures, effectful outer actual ordering, independent user chains and native/graph-change/lifetime paths.

These are explicitly marked `scenario_to_instantiate_in_kernel_harness` or `partial_source_probe` in [adapter_acceptance.json](adapter_acceptance.json). No missing test body is represented as executable or passed.

<a id="place-actual-integration"></a>
## PA01: internal place transport versus declaration actuals

**Pending kernel integration; `NOT_RUN` in the three execution directions.** This is a new gate, separate from the 31 A01–A20/B01–B11 specification cases. The real provider for [prepare](../KERNEL_REQUIREMENTS.md#prepareoperation-entries) must demonstrate the distinction already encoded by `FxTransportKinds\const\place` and `FxTransportKinds\const\actual`; the existence of these records is not an implementation of that behavior.

| Part of PA01 | Required observation |
| --- | --- |
| A predicate receives internal `place` entries for two selected primitive source inputs and reads only the first | Only the first demanded default is obtained. The other default, with its own observable counter or failure, remains untouched; preparation enters no target body. |
| The predicate changes its own received primitive formal | The source's own place is not silently turned into an alias. Transparent dynamic caller-place writes also require dynamic on the selected caller field under ordinary lexical write rules; shared reference targets retain their ordinary explicit-reference behavior. Admission, failure order and borrowed-frame lifetime remain enforced. |
| An explicit `actual` contains a declaration Structure whose internal name coincides with another formal | The selected positional or written outer-label destination is retained. No internal-name remapping occurs, and transfer does not execute the initializer. If the receiving input requires a primitive and does not admit that Structure, the ordinary refusal occurs without evaluating the initializer to manufacture a primitive value. |
| An admitted declaration actual is subsequently executed with its associated body | Its preserved form, receiving-root declared place and live source-context body places follow the ordinary declaration/body contract; the transport invents neither a new closure nor an eager initializer read. |

Instantiate these observations in the actual kernel harness and record the event counters, destination mapping, input/place identities and release behavior. A source-level substitute that passes a declaration to a primitive formal is not evidence for internal `place` transport. No new public receiver, lazy collection or argument syntax is specified by this gate. Until the provider is connected and these observations are run, deferred primitive-input forwarding remains an integration requirement rather than demonstrated package behavior.

<a id="reentry-and-cleanup"></a>
## Reentry and cleanup: eight additional prepared observations

The three LMX sources [reentry_once.lm3](reentry_once.lm3),
[reentry_map.lm3](reentry_map.lm3) and
[reentry_bracket.lm3](reentry_bracket.lm3) supply eight separate observations
recorded in [reentry_cases.json](reentry_cases.json). They are additional to the
31 A01–A20/B01–B11 cases and PA01. **All parser, compiler and runtime checks,
including the three execution directions, remain `NOT_RUN`.**

Load the current assembled receiver definitions and a real provider, make these
DATA fragments available through the normal source mechanism, and invoke each
listed method by an ordinary call after R0 startup. Each case resets its explicit
journal. The returned observations and journal fields are the expected evidence;
there is no invented test runner, root-entry convention or diagnostic assertion.

| ID | Ordinary call | Expected observations |
| --- | --- | --- |
| RF01 | `FxReentryOnceCase\run()` | Outer, inner, outer yield `21, 20, 21`; each body runs once. The returned decimal encoding is `21202111`, with journal counts `1, 1`. |
| RF02 | `FxReentryMapCase\run()` | The returned `[]@` contains typed records with values `31, 32`; outer and inner callback counts are `2, 4`. |
| RB01 | `FxReentryBracketCases\controlDemand()` | Returns `1` from the direct `FxTypeToken` catch; the computed release default is demanded once, with acquire, action and release counts all `0`. |
| RB02 | `FxReentryBracketCases\acquireFailure()` | Returns `1`; acquire runs once, action and release never run; the stored failure names `ReentryAcquireFailure` with payload `10`. |
| RB03 | `FxReentryBracketCases\actionFailure()` | Returns `1`; acquire, action and release each run once; the stored failure names `ReentryActionFailure` with payload `10`. |
| RB04 | `FxReentryBracketCases\success()` | Returns `11`; acquire, action and release each run once. |
| RB05 | `FxReentryBracketCases\releaseFailure()` | Returns `1`; acquire, action and release each run once; the stored failure names `ReentryReleaseFailure` with payload `10`. |
| RB06 | `FxReentryBracketCases\nestedAcquire()` | Returns outer result `13`, retaining inner result `22`; each resource is acquired, used and released once. Outer resource is `10`, inner resource is `20`; release order is `20, 10`, encoded as `2010`. |

RB01 uses the ordinary model-first `merge` to derive an `around` DATA description
with a computed `release` default. The original observation journal is supplied
explicitly through the fixture's `probe` input. The call omits `release`, so the
failure occurs when the library's `@: closeResource := release` first demands it
inside CODE. An explicit actual such as `release := FailingProducer()` would
exercise earlier actual evaluation and would not test this boundary. The four
control reads before acquisition are an explicit library choice described in
[the implementation](../ADAPTER_IMPLEMENTATION.md), without changing the ordinary
call's demand rules.

RB06 starts the inner `around` from the **outer acquire callback**. This makes
incorrect aliasing of the two frames' `release`, `action` or `arguments` observable:
the outer call must still use its previously selected controls and bias `3`,
while the inner call uses its controls and bias `2`. Each invocation retains its
ready references and resource list in its own CODE locals; referent graphs are
not deep-copied. Each call has its own input places. Changes through shared pointers remain visible.

`FxAround` returns a typed-record reference, so successful numeric case results
use ordinary dereference. Its declared callback failures are exposed through
`FxCallFailure(outcome)`; the three failure cases store that outcome and report
its original failure name and payload. RB01 instead catches the direct
`FxTypeToken` from its computed control default before acquisition. A source
review of these catches and counters provides no evidence that cleanup or frame
lifetime already works in an interpreter or native provider.

## Four execution directions and evidence

Run I→I, I→N, N→I and N→N after explicit native compilation. Record actual native entries taken; silently interpreting the whole native case does not count. For each ID record the event journal, entered body count, observed place identities/initialization states, true result model or failure payload, cleanup order and ownership evidence. Frame release and no use-after-release require native/mixed checks, not just final numbers.

A completed kernel report should supply its real build/run commands and versions. Current package checks only syntax-like text properties, declared finite edges and assembly completeness; none is a kernel acceptance result.
