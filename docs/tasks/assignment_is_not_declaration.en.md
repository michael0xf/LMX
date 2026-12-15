# Assignment updates a resolved place

**Working revision · 14 December 2026.** This task follows the [latest author decisions](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md). The date in its filename records its origin; the previous proposal remains in Git history. Requirements and expected observations below are not a runtime receipt for the repaired implementation. See the [migration report](../MIGRATION_2026-12-14_DRAFTS.ru.md) for checks actually performed.

## Declaration and assignment

`x :int 5` declares one named typed record. `int: x := 5, y := 8` is a grouped declaration with dense `[2]int` storage. The declaration operators are valid in CODE as well as DATA; a user structure does not declare variables merely by enclosing unknown atoms.

`x := value` updates the place already selected by the ordinary binding rules. It creates neither a new declaration nor an extra graph field. Execution of that assignment does not replace its source operator. The graph builder may still compute closed built-in constant expressions when constructing terminal primitives.

## Place ownership

An actual, admitted omitted input or default fills an own callee formal. Writing that own formal never copies its value back to the caller merely because the header is shared. A free lexical name may denote a real active outer place; writing that place changes it immediately. A retained fallback value remains a separate working value, while a reference value preserves the reference to its target.

Typed `context` enables lookup through caller frames. A direct contextual write needs the selected source's permission and ordinary write rights; read/fill permission belongs at the receiving declaration. The binding must not be silently changed to another source on a refused write.

## Graph storage

`Object\field` explicitly addresses its named graph record. An initialized published field supports an admitted value write while retaining its type. An uninitialized graph record has no value payload: declare `field :int 0` when persistent scalar writes are required. Filling the frame place does not initialize that graph record.

The standalone leading `\` and `\field` select lexical graph scope. Address-taking is prefix `@`; dereference is postfix `@`. `@(Object\field)` addresses the whole selected place. Ordinary address-taking is not automatic publication; returning a local reference uses the established returned-local lifetime rule.

Physical slot retargeting and writing an addressed typed value remain different operations. Import and copy preserve original targets and their parents. Merge alone performs the admitted graph reconstruction with remapped parents.

## Repeated declarations and native code

Distinct same-named declarations at one level are allowed. Subsequent ambiguous access requires `(n)name`. A fresh execution of one source declaration is not a new source occurrence. A nested declaration has its ordinary lexical scope.

Native L2 performs the translated writes using prepared addresses. It does not look up runtime names, re-read const/immutable markers or monitor all graph writes. Explicitly requested operations such as graph editing retain their own contracts.

[Declarations and binding](../spec/LMX_semantics.en.md#binding-places) · [graph and frame](LMX_Author_Clarification_Uninit_Graph_Assignment_2026-11-21.md).
