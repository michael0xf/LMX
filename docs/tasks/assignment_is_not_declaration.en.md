# Assignment is not declaration

**Historical assignment.** The text and examples below retain their earlier edition; they are not the current language contract or evidence of a repaired implementation. Use the [current repair rules](../../lmx-dev/redesign/astra/01-LMX-rules.ru.md) and [archive status](README.md#current-repair-status). Source changes and dated receipts are not re-certified by this documentation review.

> **Historical notes · 27 November 2026.** The numeric `uninit:T` code is historical. The record now stores a TypeRef with no value payload. [Current references](README.md#standalone-status)

**Status:** applied documentation requirement, reconciled with the accepted rules through 2026-12-01.
The directory name Old_TZ does not make its surviving contracts optional. This revision states the current rule;
it does not claim that a runtime or native/walker test has passed.
See [assignment](../spec/LMX_semantics.en.md#assign-known),
[binding](../spec/LMX_semantics.en.md#binding-places), and [addressing](../spec/L2_spec_en.md#lowlevel-address).

An assignment updates an already resolved place. It creates no declaration or second field, and executing it
does not implicitly replace its own receiver record. All receivers remain as written; computations and
transformations occur exclusively in the namespace. Terminal primitive declarations are represented directly
as `{type value}` at the address referenced by their Structure cell and remain part of the complete source graph.
This does not permit evaluation of an arbitrary initializer during graph construction.

An explicit graph assignment can replace any selected source structure, including a `for`, `if`, `merge`,
`copy`, `import`, or assignment receiver. There is no special unreplaceable executable representation.
Where a replacement needs recompilation, use the existing explicit compile/endturn restart boundary.

The write target is determined by the ordinary binding contract:

- An explicit ordinary actual, autofill, or preserved fallback supplies an own namespace place; writing it does
  not write back to its source.
- A permitted direct binding of a free name to a caller local uses that actual place; a write changes it immediately.
  Dynamic writes require `dynamic` on the selected caller declaration. Own argument places still have no copy-back.
- An explicit value assignment to an initialized graph field preserves its type and follows the applicable
  const, immutable, ownership, and lifetime rules. Retargeting a physical storage slot through an explicit `[]@` view follows its raw-address element contract; an lmx element must still point to a valid arena value record. A typed machine-storage dereference retains its own
  ordinary storage-write contract.

Thus a bare assignment to an outer name y does not create a field `M\y` in the method's source Structure.
A native hidden pointer transports a selected logical place without adding a pointer level to y's LMX type.
Address-taking selects that place's real storage and does not extend its lifetime.
An uninitialized graph leaf has no T-value storage to address: its record contains only TypeRef,
with `sizeof(value) = 0`. `struct\novalue := 5` is rejected when `novalue` was declared without an initializer.
Declare `int: novalue 0` if that field must be writable in the graph. Frame-local assignment leaves the source
graph unchanged; explicit argument passing and permitted binding transmit the frame value without publishing
it into that source record. Binding removes the need to spell out the corresponding argument.
[Latest author clarification](LMX_Author_Clarification_Uninit_Graph_Assignment_2026-11-21.md).
Reserved node remains lexical; it is not a synonym for a dynamically selected namespace or the current stream
recipient. Explicit `@Structure` is a numeric address, not a request for a copied descriptor.

Declarations and assignment remain distinct. Two distinct same-named variable declarations at one level are errors in DATA and CODE, even with the same type or no RHS. Repeated execution of one source declaration, in a loop or later invocation, is not a duplicate declaration and retains its ordinary place/initializer behavior. A nested declaration shadows with a distinct place. Same-named ordinary Structures remain separate occurrences selected by `S\[N]field`; a bare path is ambiguous when more than one occurrence matches.

The former argument-to-own-field promotion, load/cache/dirty publication, shared direct-access cache, and flush
are withdrawn. Message publication and explicit graph mutations keep their own contracts. Import and DATA
acceptance of copy/merge streams do not mutate the clean source graph. All three receivers always consume ordinary CODE arguments, including in DATA placement; whole named sources use `@Struct`, anonymous groups retain their boundaries, and reached non-operator lmx values expand without calling the referenced Structure.
[Current frame contract](../spec/LMX_semantics.en.md#call-frame-20261115),
[field-stream requirements](LMX_Fable_TZ_Import_Copy_Merge_Field_Streams_2026-11-21.md).
