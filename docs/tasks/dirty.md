# Working state without load/cache/dirty publication

**Working revision · 14 December 2026.** This task follows the [latest author decisions](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). The date in its filename records its origin; the previous proposal remains in Git history. Requirements and expected observations below are not a runtime receipt for the repaired implementation. See the [migration report](../MIGRATION_2026-12-14_DRAFTS.ru.md) for checks actually performed.

## 1. The active frame

A call uses the actual parent of its selected CODE as DATA. Each own formal and local belongs to that activation. A supplied actual suppresses the matching default; deferred computations run when demanded. Reaching a declaration again follows ordinary initialization, not an implicit permanent cache in its source record.

A free lexical name may address an active outer place. Typed `context` permits caller-chain lookup under the ordinary source and write rules. Own filled places have no copy-back; direct bindings write their actual selected place immediately. These distinctions must survive native lowering.

## 2. The complete graph

The graph keeps operators, declarations, written groups and terminal primitives. The builder calculates closed built-in primitive expressions. Other computations retain their structures and run in their lexical activation. A single `x :int 5` is direct published storage; `int: x := 5, y := 8` is a grouped dense array. Repeated declarations remain separate occurrences selected by `(n)name`.

Initial `\` addresses lexical graph scope. An explicit graph write is distinct from a local frame assignment. An uninitialized graph leaf has no ready value payload; a writable published field needs an initializer. A frame value does not silently create that payload.

## 3. Publication and composition

There is no load/cache/dirty publication protocol, flush receiver, automatic exit write-back or hidden working graph. Message publication and explicit graph editing retain their own contracts. Copy/import preserve original targets and parent; merge rebuilds the admitted graph with one shared map. A collecting group never becomes a method's DATA merely by receiving its reference.

## 4. Checks and native code

Translation prepares addresses, types and applicable permissions. Native L2 neither searches names nor re-reads modifier flags nor monitors all graph writes. Explicit operations remain explicit. Modifier marks are true entries in arena address sets; they do not multiply shared type descriptors.

`sys.check`, `sys.checkL3` and `sys.translate` do not run the application or its tests. Explicit `sys.compile` performs its specified test/build sequence and installs the prepared entry at endturn. A graph edit alone does not rewrite a currently running native method. The admission operator is `satisfies`; old `implements` is not an alternate runtime mechanism.

Record new native/interpreter/bridge observations against the repaired sources. Historical receipts retain their original source identity and do not establish current acceptance.

<!-- Stable anchors of the task before the repair. -->
<a id="1-what-remains"></a>
<a id="2-what-is-withdrawn"></a>
<a id="3-what-publication-still-means"></a>
<a id="4-where-checks-belong"></a>
