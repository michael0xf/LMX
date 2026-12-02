# Source specification comparison and provenance

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

This note preserves the reported comparison of two historical source files on 2026-09-19:

- C:/Nyasha_Planet/lingvamyxa/Lingvamyxa_spec.txt
- C:/Nyasha_Planet/L1/Lingvamyxa_spec.txt

The original comparison reported 596 added and 33 removed lines in 19 changed regions in the L1 copy.
It reported line-for-line agreement in grammar sections §0.0.2, §§3.4–4.10, §§6.1–6.4, §7.5, §§8.1–8.4,
§§11–13, §15, §16.4, and §§20.1–20.3. The §6.5 addition concerned array storage.

The original source files, full diff, and machine comparison report are not included in this standalone archive.
These counts and digests are retained provenance claims, not a comparison rerun for this revision and not additional
LMX semantics. The archive is usable without those missing artifacts.

| Historical section | Reported L1 change |
|---|---|
| §2 | Added the LmxMsg record with running, success, handoff_safe, root, and index; other management data remained graph contents. |
| §2, §6.5 | Clarified nonmoving arena arrays, typed descriptor arrays, and one address-to-description table with binary search; known-type writes use real cells rather than separate owner/eternal-range lists. |
| §19.28.R2.2 | Clarified Message/L3 Thread relationships, one writing lane per arena, mailbox synchronization, scheduling, and management. |
| §19.29.2 | Restated one arena per Message and arena attachment on consumption. |
| §19.29.6 | Expanded family release, self-termination, supervision changes, and root-state rules. |
| §19.29.7 | Distinguished transferring a Message with its arena from supervision; described hierarchical addressing and no extra delivery copy. |
| §19.29.7.1 | Described the then-named copy-only path through graph copying into its own arena and transfer; removed separate envelope/deduplication identifiers and clarified timeouts and completion flags. |
| §20.5.7 | Retained synchronized as a general L2 capability rather than making one kernel's restriction a language prohibition. |

The earlier merge name for single-source copying is historical. Current copy accepts one admitted source,
merge accepts at least two, and both supply field streams. `import`, `copy`, and `merge` always consume ordinary CODE arguments, including when their output is accepted in DATA. Whole named sources use `@Struct`, anonymous groups keep their boundaries, and reached non-operator lmx links expand, including computed results. Explicit producers execute once when demanded. Copy transfers stored addresses; merge retains deep graph copying with one shared map for references and parents. These and all other current contracts are governed by
[semantics](LMX_semantics.en.md) and [grammar](LMX_grammar.en.md),
not by the older comparison.

P0 preserves a sole anonymous Structure, including an empty one. `f()`, f:, and an explicitly empty vertical
body have an empty Frame-body; f: () is `f(())` with one empty Structure field.
A blank physical line outside shielded content completes the whole current block to its document root without
creating a field or return. These rules supersede any historical P0 unwrapping or level-0-only empty-line
annotation. See [empty bodies](LMX_grammar.en.md#empty-colon) and [source levels](LMX_grammar.en.md#levels).

Expression grouping selects written occurrences without executing them. The operation consumes its inputs under its own VALUE, PLACE, TYPE, DATA or unevaluated contract. The three operator shapes are infix left/depth/right, prefix depth/right and suffix left/depth, checked bilateral first. Right is one argument, including a group where written. `(a b c) := (a c b)` therefore presents one left and one right group to assignment. Every reached lmx is matched as an operator or expanded at its current sequence position, continuing from the first inserted element. This includes computed lmx results, without replaying producers or eagerly evaluating unused branches. Anonymous groups and ordinary Array pointers do not gain lmx expansion. `linear` evaluates left to right without priority comparison at that level. Signature extraction includes frame-variable requirements even from computed declarations and ignores their names/initializers for identity. Call targets are selected before ordered DATA filling; W/E alternatives are removed. See the [current revision](REVISION_2026-12-01_LMX.md) and [grouping contract](EXPRESSION_GROUPING.md). Production language execution for these changes is **NOT_RUN**.

All receivers remain as written in the source graph, with terminal primitive declarations represented directly
as `{type value}` at the addresses held by Structure cells. These leaves are part of the complete literal source.
The semantics also fixes code-only zero-payload [uninit](LMX_semantics.en.md#uninit-zero-payload) and ordinary graph-fragment replacement, including executable receiver structures ([graph assignment](LMX_semantics.en.md#graph-fragment-assignment));
the existing compile/endturn boundary handles required machine updates. Computations and transformations belong
to the namespace. Historical excerpts or examples
do not authorize graph rewriting, executable fn/sub forms, a sys operand registry, or container-valued merge.

Reported source SHA-256 values:

| Historical source | SHA-256 |
|---|---|
| lingvamyxa | d4bb1e70c9d660b185ec084ed4c636ce75bc08dd100786c754401017cade221c |
| L1 | bdb1a6411a47f1cfc9721c1ff002a001cb7fd19cd087ce15fb398f085cc71b53 |

<!-- receiver-integration-2026-11-22 -->
<a id="receiver-source-forms"></a>
## Additional receiver forms

| Form or concept | Role |
| --- | --- |
| `satisfies` | Current spelling of ordinary directional admission, with unchanged Consumer and positional signature-matching rules |
| `Name :: DATA` | Existing named signature description; its relationship with call is unchanged |
| `` `->`(A; B) `` / `A -> B` | Same signature kind; input TYPE tokens precede the final result TYPE token; interchangeable in other uses |
| `import: fun` then `curry`, `partial`, `map`, etc. | Ordinary direct receiver names referring to their actual owners |
| A Structure used as an argument/result vector | The existing Array<@> storage, without an items wrapper |
| `(value record)` | A reference to a prepared typed value record with ordinary lifetime rules |
| Maybe / Result / Bounce | Ordinary library Structures over record references and explicit tags |

See the [complete receiver chapter](LMX_semantics.en.md#functional-receivers)
and the [kernel integration](kernel-implementation.en.md#receiver-kernel-integration) for contracts,
implementation links and acceptance conditions.

<a id="unified-20261122"></a>
## Sources for the current unified edition

The only baseline is the user's uploaded archive. Its root type specification has explicit priority over superseded forms in 1/. The sequence and Pattern specifications share that type contract. Callable adapter requirements come from the uploaded semantics §37. Current examples and their earlier alternatives are preserved from that same baseline. The [unified chapter](CORE_SEQUENCES_REGEX.en.md) records the resulting norm; [the edition report](REVISION_2026-11-22.md) records what was actually changed and verified.
