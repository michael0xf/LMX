# Complete source graph, frame values and explicit graph assignment

**Working revision · 14 December 2026.** This task follows the [latest author decisions](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). The date in its filename records its origin; the previous proposal remains in Git history. Requirements and expected observations below are not a runtime receipt for the repaired implementation. See the [migration report](../MIGRATION_2026-12-14_DRAFTS.ru.md) for checks actually performed.

## 1. The graph contains the complete program

The graph contains source structures, operators, arguments, retained comments and terminal primitive leaves. Each operator application has its ordinary structural representation. A terminal primitive declaration has a direct typed record; its containing storage holds a pointer to the value. Its written name is accessible through the shared `address → name` table, including the text name of a numeric atom.

A closed expression of primitive constants using admitted built-in operations is calculated by the graph builder. Thus `saved :int (2 + 2)` records 4. An expression using a variable or user call remains a computation and runs in its frame. This is neither arbitrary user-code execution while building the graph nor a second hidden executable graph.

Compiled native methods accompany the graph. They do not contain an authoritative replacement graph or a persistent copy of the program namespace. R0 has its ordinary local reference to its graph and no artificial DATA self-binding.

## 2. An uninitialized source record and its frame place differ

A source declaration without a value has its type requirement and no ready value payload. A ready zero or null pointer is an initialized value, not an absence encoding. A frame may obtain a value from an actual, an active lexical place, a default or admitted typed context lookup. None of those routes silently adds payload to the source record.

```lmx
Values:
    pending :int
    saved :int 0
```

`Values\saved := 5` addresses existing initialized graph storage. `Values\pending := 5` cannot write an int into a source record with no int payload. To support graph value writes, initialize the published field. The corresponding own place in an invocation can still be filled or assigned according to its frame contract.

An explicit storage-slot replacement is a different operation: it replaces that slot's pointer with another admitted record reference. It does not retroactively make the absent payload writable through the original primitive path.

## 3. Own formals, free lexical names and context

An explicit actual suppresses the formal's default and fills the callee's own place. Writing that place has no automatic copy-back. An omitted formal can obtain an available active lexical value while remaining an own formal. A free name with no own declaration can instead denote the active outer place itself; an allowed write changes that place.

`context` is a typed declaration modifier that permits caller-chain lookup. Source permission is unnecessary merely to read or fill an own callee place. A direct contextual write additionally requires permission on the selected source and its ordinary write constraints. The old `dynamic` spelling and untyped contextual form are not current contracts.

Native L2 uses addresses and offsets prepared by translation. It does not inspect modifier strings or monitor graph reads and writes. Arena modifier tables contain true entries only; absence means false. Modifiers do not require all combinations of primitive-type descriptors.

## 4. Copy and merge have different contracts

| Operation | Material received | Parent of referenced methods |
| --- | --- | --- |
| `import` | Eligible original root constant declarations | Preserved |
| `copy` | Addresses copied into new storage slots | Preserved |
| `merge` | Deeply copied admitted composition with one common map | Rebuilt and redirected by that map |

A collecting group has its own slots; receiving a method pointer does not make that group the method's DATA. Copy preserves shared target records. Merge retains sharing and cycles within the copied graph while giving ordinary mutable material distinct storage. Qualified permanent branches and reusable native implementations keep their separately specified retention rules.

## 5. Explicit graph replacement

An explicit edit can replace a selected source structure, including a loop, branch, import, copy, merge or assignment. Recompilation and installation follow the explicit entry-point test/compile/endturn boundary. Ordinary local execution does not replace its source operator or revise a running native method by itself.

A whole path is one `\` structure. Initial `\` selects lexical graph scope; postfix `@` dereferences a value. Singleton published fields have direct paths. Grouped declarations retain their array head and contiguous storage. Repeated declarations are legal and use `(n)name` when the name is ambiguous.

## 6. Required observations

Verify a constant initializer stored as a terminal value, a deferred user initializer executed only when demanded, an uninitialized graph record with an initialized frame place, own-formal writes versus lexical free-name writes, explicit graph writes, copy's shared targets, merge's rebuilt parents, and repeated named occurrences. No hidden runtime names, second working graph, automatic local publication or blanket write-back is part of these observations.

The previous dated note remains in Git history. This repaired task does not rewrite the results of any older parser, translator or native run.

<!-- Stable anchors of the task before the repair. -->
<a id="complete-source-graph"></a>
<a id="graph-and-methods-binary"></a>
<a id="no-working-graph"></a>
<a id="private-without-marked-graph"></a>
<a id="dynamic-without-marked-graph"></a>
<a id="uninit-zero-payload"></a>
<a id="frame-and-graph-assignment"></a>
<a id="import-copy-merge-identity"></a>
<a id="receiver-replacement"></a>
<a id="regression-obligations"></a>
<a id="1-the-clean-graph-represents-the-complete-written-program"></a>
<a id="11-the-graph-and-the-binary-are-the-program-representation"></a>
<a id="12-removing-the-working-graph-is-the-primary-requirement"></a>
<a id="13-binding-modifiers-are-read-from-that-same-graph"></a>
<a id="2-uninitt-has-no-value-payload"></a>
<a id="3-assignment-in-a-frame-and-assignment-to-the-graph"></a>
<a id="31-import-deep-copying-and-distinct-receiving-cells"></a>
<a id="4-executable-structures-can-also-be-replaced"></a>
<a id="5-required-regression-observations"></a>
