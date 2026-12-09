# L1 Specification

<a id="graph-records-and-execution"></a>
Written receivers, operators, modifiers and expressions, including square-bracket contents, remain ordinary LMX graph Structures. They acquire their effects in the executing CODE/frame context under the selected receiver contract. Raw graph `\`/`[]` reads and writes use the ordinary Structure/Array rules without restrictions inferred merely from those semantic roles. Uninitialized scalar/pointer places and terminal primitive declarations refer directly to arena `{type value}` records; an uninitialized payload has zero bytes, not numeric zero. An Array declaration always has its instance descriptor in value and is never such an uninitialized record. All of that information remains reachable from the graph. [Representation and execution](LMX_semantics.en.md#pure-graph-and-execution).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

L1 is the generated intermediate representation used to lower the kernel to C99. Graph-language rules belong to [L3](LMX_semantics.en.md) and [L2](L2_spec_en.md); only the C projection remains here. Current translator status and transitional hand-written L1 belong to the [implementation notes](implementation-notes.en.md).

<a id="scope"></a>
## 1. Scope

`l1trans` lowers `.lm1` to one C99 translation unit. L1 itself does not define arenas, `satisfies`, or graph visibility as language operations. The kernel library implements them explicitly. The self-build target is L3 with L2 insertions; L1 remains intermediate.

<a id="translator"></a>
## 2. Translator

LMX source parsing and Expression grouping in the target L1 pipeline use the same single parser and the same shared grouper as the other LMX consumers. The square helper delegates expressions and `{...}` back to that parser. L1 generation consumes the resulting grouping and introduces no independent precedence algorithm or scale adapter. [Shared-code requirement](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

L1 resolves its C-like declarations and expressions. Prefix `@x` takes the address of C cell `x`, prefix `\p` loads through a pointer, and `p\field` accesses a field through a pointer. Declarative `@ⁿ:` sets the corresponding C pointer depth. The historical argument order for pointer declarations in hand-written L1 is not a permanent exception: target intermediate L1 must follow the shared L2/L3 order “name, requirement, value.” Foreign C symbols use explicit `c.name`.

<a id="lmx"></a>
## 3. Lmx in L1

The target C projection of [L2 §2](L2_spec_en.md#lmx) is the flat Lmx header
parent/length/storage, without embedded VoidArray, native, capacity or shape fields.
A Structure/Array reference points to that header; Structure and Array<@> use
`void *` slots, while numeric Array<T> uses dense T. Every graph record, including
primitives, stores a direct TypeRef immediately before its payload. TypeRef points
to the canonical immutable system Structure of the complete normalized LEFT;
it is not an int counter/index. Width is B = LMX_POINTER_SIZE in bytes;
the C projection defines LMX_POINTER_SIZE as sizeof(TypeRef). It is independent
of size_t, which remains the type for sizes/lengths. There is no second prefix
field. Padding precedes
the prefix so both pointer and payload are aligned. Eligible scalar/pointer uninit has only TypeRef,
no payload. An Array declaration always has its instance descriptor in value. Dense elements and native locals have no individual record prefix.
[L2 physical layout and C illustration](L2_spec_en.md#value-record).

An Array declaration immediately creates its instance `Lmx(parent/length/storage)`
in `value`; `type` refers to the shared canonical Array TYPE description. There
is no uninitialized Array. Primitive-element initialization is separate: allocation
does not promise zero-filled elements. Every consumed Array TYPE is materialized
or interned even when used only as the target of `@[]T` or another pointer TYPE.
A pointer TYPE refers to its target description; a pointer-only declaration does
not allocate a target Array instance and may retain ordinary uninitialized pointer
state.

If all axis lengths are specified, declaration immediately allocates fixed storage
for their product, including a zero product. This fixed Array has no capacity and
its length cannot change. If any axis length is unspecified, the Array is dynamic;
reserve is proportional to the explicitly specified axes without a prescribed
unknown-axis factor. Only dynamic Arrays have `sys\capacity`/`sys\reserve` and
admitted resize. A dynamic instance may omit its extra reserve entry when capacity
equals length, but it remains dynamic. Fixed Arrays do not obtain synthetic capacity
from length. Rank/axis constraints belong to shared TYPE; reserve and access/lifetime
context belong to the instance and do not create a reserve-specific TYPE.

Array `:=` copies elements into the existing destination storage. Exact shape,
element admission and the pre-write RHS snapshot remain required. Descriptor,
parent, TypeRef, length and storage pointer remain the destination's. Resize is
separate; passing the same Array by reference uses pointers. All ordinary pointer types support admitted target operations transparently.
For assignment, obtain RHS once and use its type and the existing conversion/
`satisfies` contract. A pointer RHS assigns the pointer itself under its pointer
TYPE admission. A numeric RHS is an address candidate: bare `@` accepts every
numeric address, and a typed pointer checks that address against its target
requirement. Addresses are stable; the TypeRef immediately before the target
value supplies the type used by `satisfies` and the conversion table. Zero is
admitted by this same address contract and resets the pointer; it is not a
separate assignment rule. Failed address admission does not fall back to writing
the numeric value into the pointee. A nonpointer, nonnumeric Array RHS instead
copies elements into the existing target Array storage. Never dereference a
pointer RHS to find another assignment interpretation or obtain RHS twice.
Repeated pointer depth preserves the full receiving requirement. An absent/null
target cannot supply a write-through place. `lmx-link` has a distinct TYPE and
translation contract; use explicit `@link` for the target address supplied to an
ordinary pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

See [declaration](ARRAY_STORAGE.en.md#array-declaration),
[fixed/dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic),
[TYPE materialization](ARRAY_STORAGE.en.md#type-materialization) and
[element assignment](ARRAY_STORAGE.en.md#mutation).

Equal normalized requirements share TYPE; copying/restoration keep the declared constraints and canonical identity.

This is the target ABI, with production acceptance **NOT_RUN**. The generator and
old int-code listings still require the [TypeRef migration](../../projects/kernel-runtime.md#type-layout);
existing receipts do not establish compatibility. [Implementation status](implementation-notes.en.md#l2-status).
Graph records gain no names or hidden execution fields. Thread's child List remains separate.

Lowering ordinary receiver [`sys\descriptor`](L2_spec_en.md#get-descriptor) with a Structure/Array value returns a Structure of addresses of the three actual header fields: `Lmx **`, `size_t *`, `void **`. A dereferenced write directly addresses and changes the original field; writing a field of the returned Structure changes its pointer. This does not authorize changing fixed Array length or replacing a whole Array descriptor by assignment. There is no proxy, delayed writeback, or new opcode. Arbitrary finite pointer depth and Array rank use the common typed path; L1 retains its own “type — name” declaration order.

`sys\typeof(obj)` already returns the canonical TypeRef. The more specific
system-TYPE overload `sys\descriptor(sys\typeof(obj))` returns that **same**
immutable Structure, with no integer lookup, copied description or per-Array
allocation. Only the canonical TYPE contract selects this branch; ordinary user
Structures keep the three-field-address overload. The metadata exposes the full
LEFT, declared dimensions, storage and compatibility. For dynamic Arrays, `sys\capacity(obj)` reads
the optional reserve entry or returns length when it is absent. Fixed Arrays have no capacity.
No initializer-specific shape or reserve amount enters the shared type. Saved TypeRefs
stay valid while needed.
[TYPE specification](ARRAY_STORAGE.en.md#type-descriptor), production **NOT_RUN**.

Lowering parent/length/sys\storage reads header fields; sys\native obtains the native descriptor from call tables and
sys\capacity on a dynamic Array consults the optional reserve association and otherwise returns length; the query allocates neither a descriptor nor a table row. Every zero-argument form selects current data; code requires an explicit
argument. None of these queries builds an auxiliary descriptor. Data (the parent of the selected Structure), code and
node retain their roles. sys\resize/sys\reserve use dynamic Arrays; fixed Arrays have no capacity and cannot change length. Lmx contains neither native nor
capacity.

`sys\descriptor` likewise accepts an explicit S or defaults to the current data
(the parent of the executed Structure); the former spelling `sys\descriptor() = sys\descriptor(data)` through the special name `data`
is removed ([what is removed](LMX_semantics.en.md#removed-builtins)). This choice also applies inside nested control bodies;
lowering this ordinary object/default contract returns the selected Structure's field addresses; a canonical TYPE actual selects the more specific identity contract above.

`lmx` is the distinct **lmx-link** TYPE referring to the Array representing an
existing LMX Structure. It is neither that Array value nor an ordinary pointer
TYPE. In code, both the link and explicit `@link` have the same value: the address
of the target Structure. Their TYPEs and translation rules differ. `@link` yields
an ordinary pointer to that target, not the address of the link cell and not an
extra pointer level. Ordinary `@p`, where p is an ordinary pointer variable,
continues to address p's cell. A consumer that explicitly accepts a link value
copies that reference without allocating another `parent/length/storage` header.
In an argument list, a data link is processed within its own region under [the common Expression rules](EXPRESSION_ALGORITHM.md#expression-data-group).
`[]lmx` stores lmx-links; `[]@` stores raw void-pointer values and `[]int` stores
ints directly. Dense elements have no individual `{type value}` prefix.
Structure storage holds addresses of the value parts of typed arena records.
Its name table maps names to **slot addresses**, not the addresses held there.

The default conversion is directed: `lmx` can be admitted to `[]@`, but an
arbitrary `[]@` does not implicitly narrow to `lmx`. The graph-address contract
must be validated. An Array pointer can use ordinary Array access without an
extra header allocation; indexability alone does not enable `lmx` expansion.
Named Array writes copy admitted elements into existing storage; ordinary pointer writes
use pointer/address admission or target-write behavior from the obtained RHS type,
including numeric-address conversion under `satisfies`. Raw `[]@` element
writes replace the stored address while preserving the slot's name. Dense int
element writes store ints. [Storage contract](ARRAY_STORAGE.en.md#direct-storage).

<a id="interpretable-tree"></a>
### 3.1. Tree projection

Lowering preserves the full graph for the walker and `sys\toLmx`; later mutation changes that same graph. It allocates no `leaf` wrapper for an already typed primitive cell and stores no names in graph records. The name table and comments serve text output of the current graph, not execution. The full contract is [L2 §2.1](L2_spec_en.md#interpretable-tree).

Lowering `sys\indexof(field parent)` finds the unique reference occurrence and returns its physical
index; absence or ambiguity is an error. `sys\indexof(field index parent)` selects occurrence index,
counted from zero, and returns its physical position; a missing occurrence is an error.
Use common Structure/Array<@> addressing without an additional index table.
[L2 contract](L2_spec_en.md#system-indexof).

<a id="type-by-range"></a>
## 4. Type by range

The norm ([L2 §3](L2_spec_en.md#value-record)) stores a direct TypeRef to the
canonical complete type Structure before each graph payload. Arena intervals
identify ownership only; all records share one stream. A model does not create
another C layout merely through its name. Ordinary and immutable Structures have
different complete descriptions. Legacy LmxRange classification, separate typed
pools and integer-prefix listings require migration and are not the current
implementation of this TypeRef contract ([kernel](kernel-implementation.en.md)).

<a id="pool"></a>
## 5. Pool

Records are issued one after another from the chunks of the arena. Growth adds a chunk instead of moving live records through `realloc`. Chunks belong to the arena. Today's `LmxPool` and `LmxChunk`, which allocate cells of one type, are the former scheme. See [L2 §4](L2_spec_en.md#pool).

During incremental self-build, the translator emits C99 access to a graph Array's `void *storage` through a pointer `T *` of the actual element type selected by the TypeRef of the Array's record. The storage is allocated for elements of that very type with suitable alignment: a cast does not redefine the effective type of existing backing. Graph-reference slots retain their separate `void **` contract, not an incompatible `T **` access. Thus one common Array Structure lowers to different typed arrays without a new language object for every `T`.

<a id="method-array"></a>
## 6. Native entry and Array

Native descriptors are ordinary Structures with signature variants, binary-module/entry names, and L1/C paths.
They are found through the Thread arena's table `{Structure address → native implementation descriptor}`, built
like the name table. Compilation adds nothing to an executable Structure
or `catch` ([L2 §2](L2_spec_en.md#lmx)). Arrays use the common
Lmx with fixed or dynamic typed storage according to their complete TYPE; separate List growth and embedded capacity are removed. See
[L2](L2_spec_en.md#method-array).

<a id="arena"></a>
## 7. Arena

`LmxArena` owns blocks, pools, and the range index. `attach` transfers ownership without moving addresses; `mark/revert` serve atomic construction. Simple mode does not perform GC. See [L2 §6](L2_spec_en.md#arena).

<a id="message"></a>
## 8. Message

`LmxMsg` lowers to exactly four fields: `running`, `success`, `handoff_ready`, and `graph`. Its identity is its record address; there is no numeric index field. Mail and family links are not added to the Message prefix. See [L2 §7](L2_spec_en.md#message).

<a id="thread"></a>
## 9. L3 Thread

`LmxThread` contains `LmxMsg` as its first member by value, so the Thread address equals the Message-prefix address. Tail access requires exact Thread classification. `Thread.children` holds one List of direct children outside the source graph. See [L2 §8](L2_spec_en.md#thread).

<a id="root-close"></a>
### 9.1. R0

Program startup always starts R0 as an ordinary L3 Thread beneath the stub parent
and executes its CODE from the beginning. R0 has no DATA or user actuals; there
is no artificial `data = code`, empty service DATA Structure, or field `data`.
Internal Thread launch parameters are not user actuals or hidden source fields,
and the Thread's stub parent does not become a source-graph DATA parent.

The common activation mechanism skips only the absent input pass. R0 retains
ordinary CODE-local declarations, calls, dispatch, and exits. A named case or
handler is invoked normally after startup; neither a `Main` name nor a
host-selected service function replaces the root. The stub parent may deliver
its own arguments by an ordinary message to the running root. Shutdown cascades
through the sole child List; a host watchdog enforces the whole subtree timeout.
See [L2 §8.1](L2_spec_en.md#root-close) and the
[implementation sketch](kernel-implementation.en.md#root-activation).

<a id="mailbox"></a>
## 10. Mailbox

`LmxPost` holds `staged`, `outbox`, and FIFO `inbox`. An incoming slot is the pair `[target, source_arena]`; the recipient owner attaches the donor before releasing the target. The inbox ring uses a common dynamic Array with the ordinary compact/reserved capacity contract, movable storage, and a mailbox monitor; capacity=length needs no auxiliary descriptor. See [L2 §9](L2_spec_en.md#mailbox).

<a id="own"></a>
## 11. Local call frame

The norm of 2026-11-19 (binding and callables) was accepted by the author (the [decisions R01–R19](LMX_semantics.en.md#binding-decisions)) and is in force in the edition of 2026-11-21; its
application is recorded in the [current implementation contract](kernel-implementation.en.md). This section states the new norm in the
same words as [L2 §11](L2_spec_en.md#call).

<a id="call-receivers"></a>
<a id="structural-call"></a>
### Structural call and filling DATA

Resolve the target Structure first; its actual `parent(C)` supplies DATA and
result requirements. An ordinary method call is `C()` / `C(args)` or the
receiver form `C: args`; a bare atom is a `lmx` link, not an implicit call.
Same-named Structures remain distinct and require explicit occurrence selection,
for example `owner\[1]method()`. Actual types or alternative readings do not
select another same-named method.

The built-in launch forms retain their explicit inputs:

| Form | Target | Explicit target actuals | DATA |
| --- | --- | --- | --- |
| `call(@C)` | C | None supplied | actual parent(C) |
| `call(@A @C)` | C | Supplied argument container A | actual parent(C) |
| `C()` | C | Empty argument sequence | actual parent(C) |
| `C(args)` | C | Commonly processed written arguments | actual parent(C) |

`call`'s parameters are `args` and `code`; `call(code := @C)` supplies the
required target explicitly. No call substitutes another DATA parent. `NewContainer: ExistingCode`
retains a link to ExistingCode and its original parent; copying that link does
not clone or reparent the method. `node` retains its actual lexical source.

The frame already contains the DATA variable places in declaration order before
actuals fill them. The common grouper first identifies separate Expressions,
then processes each group within its own region. A data link and a computed
result retain their occurrence. Every group is an LMX Structure and Array;
during runtime Expression evaluation, single-element wrappers are removed:
`(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`.
An empty or multi-field group remains one occurrence; the source graph
stores every Structure as written.
The resulting actuals fill the known DATA places in the established order.
An operator consumes exactly its declared sides; types, WHOLE and source
contracts are unchanged. Explicit `@Struct` passes the whole Structure address.

A standalone `name := value` maps to that named DATA place. If it is the current
position it also advances the positional counter; otherwise it disables further
positional supply. Unknown names, duplicate supply and excess actuals are
errors. Demanded operations execute once in the original context and order;
unused arguments are not executed to decide a target. The active DATA frame
is reused under the existing rules, while every CODE activation retains its
own locals/control/result. [Full call contract](LMX_semantics.en.md#call-receivers).

<a id="dynamic-binding"></a>
### Receiving `dynamic` and ordinary declarations

The receiving declaration opts into dynamic lookup. An ordinary caller field needs no modifier for reading or own-place filling. A direct dynamic write to a selected caller place requires `dynamic` on that source field and the same conditions that permit the corresponding lexical write. Without a visible receiving `dynamic`, name resolution remains lexical and an ordinary empty input is not filled by a same-named caller field. The caller namespace overlays lexical sources only for admitted dynamic receiving names; the common resolver and ordinary place ownership remain unchanged.

`dynamic: int: x` is an ordinary typed declaration permitting contextual binding. `dynamic: x` simultaneously declares a place with a computed type and permits dynamic binding; **there is no separate non-dynamic form of that computed-type declaration**. In the actual DATA/parent it contributes a formal argument position; in CODE it declares an own local place. Reflection, signature matching and partial retain that position, its source declaration and ordinary type computation from the admitted actual/selected source. They neither omit it nor silently substitute `@`. This is distinct from computing the value of an explicitly typed variable and from ordinary generic/type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Both setters and the operation methods for a declaration with no written type belong to `sys`. The interpreter at both levels and native L3 use the same checked wrappers with `satisfies` and `throws`. Native L2 calls the method core without those checks and uses the actual type to perform the action. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

An applicable active lexical DATA place is retained even when its source record has no initializer. For a new own place without that source, filling uses explicit actual, then its own data/default, then permitted dynamic filling, then ordinary uninitialized-state checks if every admitted source is absent. Filling an own typed or computed-type place does not make it an alias. A visible dynamic declaration in a more distant lexical ancestor can describe an external name, outside the current DATA/CODE: there the immediate caller place may be selected transparently, or lexical resolution retains an active outer DATA owner’s place; only source fallback without that owner supplies an own working value ([DATA frames](#retained-data-frame)). Moving that declaration into current DATA or CODE gives an own formal/local under the same rules. Dynamic lookup never extends a place's lifetime.

Explicit arguments, lexical access, node and graph paths retain their contracts. The original `dynamic` receiver stays in the clean graph; a physical path through its record is `S\dynamic\x`. There is no separate source export flag or second graph of permission flags. Source `dynamic` permits direct dynamic writes only; it does not filter ordinary dynamic reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.

**Modifier change; ordinary calls and places.** Receiving dynamic permits lookup. Source dynamic permits a direct dynamic write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source dynamic. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. The physical write `S[n] := v` follows the array rules for the execution mode. An assignment does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`. This inverts the old modifier policy without changing call selection, namespace/frame construction, place ownership or the common resolver.

<a id="private-binding"></a>
The former `private` receiver is removed. This anchor is retained only for migration; the current contract is [receiving dynamic](LMX_semantics.en.md#dynamic-binding). Remove old wrappers and adjust their graph paths rather than replacing them mechanically with dynamic.

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

The author's clarification of 2026-12-05 makes `required` demand the corresponding input's explicit actual **on every call**. A default or other declaration data, an initialized retained DATA place, lexical or dynamic sourcing, and assignment do not replace supply in the current call. DATA checks this before CODE; reached CODE `required: x` checks the same current call's input-supply fact. An own CODE local receives no input actual: its initializer cannot satisfy `required`. This is not a value-readiness check. Ordinary unmarked inputs keep their optional/default/binding contract; ordinary type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph field and an initialized lexical place in an active frame are distinct. [Full rule and observations](LMX_semantics.en.md#required-receiver).

<a id="retained-data-frame"></a>
### Reusing DATA while invoking CODE

DATA is the selected CODE's actual `parent(C)`, possibly `0`. Every invocation has separate CODE locals/control/result. At any call depth, when the retained execution context already has an active frame for that DATA, its DATA places are reused; otherwise the ordinary call creates them. Same-level methods with the same active DATA are one example of shared argument places. A source-graph pointer alone does not share an activation across unrelated contexts or Threads.

Every call repeats the existing ordinary actual-selection, evaluation, binding, admission and applicable `required` mechanism over those places. An admitted explicit actual updates the shared DATA field in the namespace/frame, not its source-graph declaration/default. An omitted actual keeps an existing value or retained computed description; it does not reinstall a source default. Default, dynamic-fill and uninitialized rules apply where no source/value is established. Signatures, arity and optional inputs are unchanged; all DATA fields need not be passed explicitly. Only a `required` input demands a new explicit actual on every call, regardless of its ready DATA place. Calls do not restore old DATA values at return or copy them back into source graph. Recursive calls follow this same reuse rule, without a fresh-DATA exception; a caller can explicitly keep a needed old value in its own CODE local.

Active outer lexical DATA owners are retained at arbitrary depth and across descendant branches. Own declarations still shadow farther owners; inactive intermediate DATA is not initialized. A saved CODE reference does not keep an ended frame alive, and an independent later call does not reuse an ended activation. Executable CODE declares no nested functions and implicitly captures no non-dynamic CODE locals. Explicit values/references/addresses and passed RAW/body source contexts keep their established contracts. See the [full DATA-frame rule](LMX_semantics.en.md#retained-data-frame) and [paired witness](examples/data_frames/README.md#own-and-retained-outer).

<a id="call-frame-20261115"></a>
### Call frame

Each independent activation context has its own DATA places; nested calls reuse an applicable active DATA frame and keep separate CODE locals ([DATA frames](#retained-data-frame)). The inputs are described by the data of the selected Structure
(`parent(C)`). `args` in `call` contains the explicitly supplied material. At entry the runtime only binds the arguments
and transfers control to CODE. The body executes its reached instructions in order. An explicit value replaces
its default source in the namespace, so that default does not execute. Ready terminal declarations use their stored
values; a computed initializer remains a description until its contract requires it. Reading an own computed input
obtains its value through the common mechanism. Explicit source-graph paths remain different: a path reads the
written record and does not execute its RHS; the record `int: field f()` is the Structure `int`, the path `D\int`.
Given `@: fptr getFuncPtr()`, consuming the local `fptr` obtains that
initializer's reference; `fptr("hello world")` then invokes the resulting callable, without treating a bare reference as
an implicit call.

DATA declarations are visible from their declaration onward in their lexical DATA scope and subordinate DATA scopes. Reached CODE locals are visible in their own activation and its nested control blocks, not captured by another called CODE Structure.
A direct path such as `S\[i]field` from an available `S` can link to a later field during clean-graph construction.
In CODE a declaring receiver introduces a local name when reached. A branch-local name stays within its branch.

<a id="shadowing-levels"></a>
A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and require explicit occurrence indexing; this does not admit duplicate variables.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

<a id="inline-declaration-control"></a>
In the [control example](LMX_semantics.en.md#inline-declaration-control), the new local `missing` has no actual, initializer, or available lexical/dynamic source. `int: seen missing` rejects the distinct `uninit:int` type; initializer 9 permits consumption while outer x stays 5. This is a negative control for absent sources. An empty source-graph record does not itself cancel binding to an initialized active lexical DATA place; the [frame-value example](examples/dynamic_binding/008_frame_value_binding.lm3) provides the positive omitted-actual control.

<a id="binding-executors"></a>
### Native code, the walker and the bridge

A DATA input is not necessarily a new unshared native local: an applicable active DATA frame is reused at any depth. In that case lowering must retain the established place and its immediate write visibility, using the existing place/address transport where needed. Ordinary by-value input lowering is valid only where it preserves that place contract; allocating a fresh copy and copying it back or restoring old arguments at return is not equivalent. A new actual updates the selected DATA place after ordinary admission, while omitted actuals retain its current source/value. The logical type remains `T`, CODE locals remain per-invocation, and independent contexts do not share frames merely because their source `D` pointers coincide.

A direct native-to-native call is kept wherever the selected implementation, types and binding are known. For a newly created unshared own place, autofill may be
lowered as a parameter of the same `T` as an explicit actual; the transparent caller place, as a hidden address of the
caller's cell; the former binding (fallback) gives an own place. A common C body may be shared between modes through
adapters, and an adapter must preserve the owner of the record and the behaviour of `@`. With identical explicit actuals
the mode of a particular hidden input may differ because of the caller's context and the receiving dynamic declaration: an existing native entry
must match the real contract or receive a correct description of the place. One code may have several actual signatures,
including a single explicit contract with different place modes (own copy, caller's place). The adapter uses the
existing ABI and place descriptors to preserve that distinction; no new user pointer types are introduced. Service C
functions, the bridge and the `call` dispatcher do not replace the caller's context with their own service locals: the
language's sources are determined by the program location of the call.

An ordinary native local has no arena header `[type][value]` ([L2 §3](L2_spec_en.md#value-record)): its type cannot be read
from the a TypeRef prefix before its address. The type, the access mode, the initialization state and the applicable restrictions of the place follow
the common place representation and the call contract. The four combinations -- native to native, native to walker,
walker to native, walker to walker -- give one observable behaviour: `x` has one logical type `T`, and a permitted
write changes the same logical place. For a run-time target unknown at translation the existing
mechanism of access to the permitted local contexts is kept; the raw C stack is not explored as a dictionary of LMX names,
and there is no static transitive closure of requirements.

Load-dirty, flush, publication of local frames and copy-back on exits are not brought back. A read through an
alias is not turned into a snapshot without proof that the observable behaviour under nested calls is kept.
Explicit compilation, the existing native/walker choice and the endturn boundary are kept; the absence of a suitable
native entry does not start hidden compilation; there are no permanent caches of all environments and no automatic
graph invalidation. `restrict` is not applied merely because a pointer is passed hidden or because of dynamic binding: such a C contract needs
a separate proof that no forbidden overlaps exist.

A transparent link does not extend lifetime; the address of a temporary C local does not become a portable structural reference,
and the rules of Message and arenas do not change. At `yield` the selected binding is not rebound to a same-named local of the new
caller: resumption uses the state of the saved activation and the ordinary lifetime restrictions.
[Norm](LMX_semantics.en.md#binding-executors).

<a id="call"></a>
## 12. Calls and explicit compilation

Known native calls the known variant directly in C using the selected actual signature and necessary
hidden arguments. Arranging this call needs no graph, call-table lookup, universal actual packaging,
or trampoline. Dynamic calls select variants in call tables; their internal ABI is not mandatory
packaging for all static calls.

sys\compile(@S) explicitly performs clean-graph construction/checking → L1 → C → the required build/test phase (interpreted) → machine compilation,
only if the tests passed, and entry registration; sys\translate returns only L1 and diagnostics. Graph writes are not tracked
for native: no automatic reset, reverse invalidation, or rebuild. For a direct A→B chain, updating A
requires compiling the unit with A and the needed B, not merely replacing B's table record.
The maintained compiler source remains L2/L3; L1/C are generated artifacts.

sys\endturn() lowers through the common system-exit mechanism with finally to the turn boundary.
Ordinary catch does not intercept it; the call does not return or retain a stack continuation.
The receiver itself changes neither running nor success. After successful explicit compilation and
endturn, the next entry uses the prepared update; without compilation endturn detects and repairs
no edits. It is neither flush nor local publication. See [L2](L2_spec_en.md#explicit-compilation).

<a id="child"></a>
## 13. Child

A child is built in its own arena. Publication adds its reference to `Thread.children` without appending a field to the source Structure. See [L2 §12](L2_spec_en.md#child).

<a id="copy-merge"></a>
## 14. Copy and merge


All three receivers consume explicit sources through the common CODE argument
mechanism, including when written inside DATA. `import` requires one or more
sources, `copy` exactly one and `merge` two or more after common sequence
processing. Pass a whole source as `@Source`: `copy(@A)`, `merge(@A @B)`.
Computed `lmx` values follow the same recursive insertion rule; there is no
single-source W/E alternative or target search. Needed source computations run
once in demand order. P0 preserves the written receiver and does not execute it.

Import exposes eligible root constant declarations by reference and retains
their original owners. Ordinary Structure definitions and constant signature
names are eligible; mutable variables are not. An import nested in another
consumer supplies only that consumer. Copy and merge do not inherit import's
const filter. The pure graph retains all repeated Structures and literals. For same-named fields, `struct\[index]field` accepts any expression returning `size_t`. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE.

Copy transfers **the addresses held in source storage slots** to destination
slots. It neither copies the addresses of the slots nor clones their typed
records, referents or lexical ancestors. Shared targets and cycles therefore
retain their identities and parents. A copied method still uses its original
parent/DATA. Destination slots are distinct: replacing one via an admitted
`[]@` view does not replace the source slot, although a write through either
alias to a shared record is visible through both. Names remain attached to
slot addresses. The explicit `sys\changeParent` operation changes parent;
copying or grouping does not. New independent mutable records require their
own ordinary construction.

Merge performs **deep graph copying**, unlike copy's transfer of stored addresses.
One merge uses one source-to-clone map across all admitted sources and fields.
It copies the complete used graph and necessary lexical chains to a zero parent;
internal references and parent links are rewritten through that same map.
Shared targets remain shared within the new graph and cycles remain cycles.
The corresponding mutable records and lexical owners have new storage; source
records and their original parents are not changed. A copied method uses its
mapped copied DATA/lexical owner. An explicit group collecting output fields has
its own receiving slots and does not become that owner. Replacing one collector
slot does not replace the corresponding owner's slot.

A properly qualified `independent: immutable` branch retains its original physical
reference after the existing preflight, with or without const. Reusable native
implementations are also retained as terminal machine references. A label,
immutable alone, independent alone or zero parent alone does not establish that
exception. All other used mutable graph material is copied. Native reuse must
still satisfy body/ABI compatibility; merge does not compile or register code,
capture activation locals, extend stored stack lifetimes or duplicate external
native resources. Each merge has its own map. This graph construction does not
change explicit link-value copying, which shares the existing target; the ordinary actual-argument stream still expands lmx-links.

Within one merge, the first source fixes model order. Later compatible matching
fields replace the admitted values of those model places, retaining their
types; new fields append. This overlay belongs to the merge operation. The enclosing graph may contain repeated fields. The receiving namespace
is not an implicit model/source. The output field stream and any explicit
collector keep the ordinary receiving contracts; a result of type `lmx`
continues common processing after it is obtained. Neither grouping nor a named
argument creates a universal exception to type-driven expansion.

All addresses retain their ordinary lifetime/ownership obligations. Copy does
not extend an arena lifetime, compile a body or register a native variant.
Same-process attach transfers chunk ownership without moving addresses;
cross-process restoration relocates recorded links. Explicit `independent`
arena preparation retains its separate relocation contract and is not this
shallow field-copy operation. [Full composition rules](LMX_semantics.en.md#composition).

sys\toLmx of a selected L3 Thread saves all tables of its arena, including call/native, not merely
R0's fields. sys\fromLmx restores the clean graph and ready ABI-compatible binary bindings after
a same-platform restart by module/entry name, without retranslating.
External tables are not automatically attached to an arbitrary S.

<a id="satisfies"></a>
## 15. satisfies

An established correspondence maps required model fields to the candidate's actual physical fields, including differing
field order. It belongs to the reception or traversal that obtained it and is retained for those reads, address-taking
operations and explicit graph writes. The arena has no persistent store of these concrete field/namespace maps
and no separate map for `call` or DATA; call-local places are not published. The common kernel's required
table of completed directed TYPE-pair checks is separate metadata: stable complete requirements reuse a
result under the applicable type/conversion context without retaining a concrete reception map.
Different field order cannot be reduced to identity ordinals; reading,
address-taking, and explicit writes to the original graph follow that same correspondence.
A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and require explicit occurrence indexing; this does not admit duplicate variables.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

The map contains no runtime names and does not keep its graph alive.

<a id="gc"></a>
## 16. Collection

`lmx_gc_collect` implements collection from arena roots including Message, graph, mail, and `Thread.children`. Simple arena mode does not collect. See [L2 §15](L2_spec_en.md#gc).

<a id="c99"></a>
## 17. C99 output

One translator invocation emits one `.c`. Strict compilation uses `-std=c99 -Wall -Wextra -Wpedantic` and diagnostics for incompatible pointers, discarded qualifiers, and implicit declarations. `struct:`, `enum:`, `fnptr:`, and `type:` lower to C declarations. This does not alter the arena memory model.

<a id="lowlevel-scope"></a>
## 18. Machine surface

L1 retains the target platform's C99 representation and numeric semantics. An L1 variable or C aggregate field is not automatically an Lmx graph cell; graph access goes through the kernel library. Identical spellings in L1 and L2 need not denote the same semantic operation.

<a id="lowlevel-address"></a>
## 19. Pointers and fields

| L1 | C99 |
| --- | --- |
| `@int: p` | `int *p` |
| `@@char: pp` | `char **pp` |
| `p := @x` | `p = &x` |
| `\p` | `*p` |
| `\p := value` | `(*p) = value` |
| `p\field` | `p->field` |
| `a[i] := value` | `a[i] = value` |

The table states the target unified spelling; transitional hand-written L1 may still need declaration-order migration. An addressable target needs valid C storage. `value\field` is a pointer step; by-value C aggregate access needs an explicit C form. By the semantics, «For a pointer, `const` prevents pointer replacement; `immutable` protects its target» ([9.3.1](../../html/LMX_semantics.en.md#qualification)), and L1 lowers the same words: `const: @char: p` gives `char *const p` and protects the pointer cell; `immutable: @char: p` gives `const char *p` and protects the characters; `const: immutable: @char: p` gives `const char *const p`. In C the target's protection is shallow, not L3 deep immutability.

Ordinary Array indexing has no from-end interpretation: `array[-1]` is not a valid way to select the last element. Negative relative offsets should be expressed through a suitable pointer, for example `\(p - 1)`, under its ordinary lifetime/allocation contract. L3 and interpreted L2 apply the existing final-element bounds check. Native L2 omits those automatic checks; their absence does not make an invalid Array access valid. A statically known invalid Array index may be diagnosed during preparation, without adding a native runtime sign/bounds check. A negative slice bound is different: `array[-1:]` selects the last element through the [slice contract](TERNARY_AND_SLICES.en.md#negative-index). Reads, writes and address-taking retain one common address calculation; no per-coordinate bounds checks or hidden row descriptors are added.

<a id="lowlevel-array"></a>
## 20. Array and raw C arrays

Ordinary `[]:` in L1 as well as L2/L3 denotes a language Array: a graph Structure on the shared `Lmx` base with typed
elements and structural `parent`. Only the explicit `c.array:` door selects a raw contiguous C array without graph
`Lmx`, arena, or hidden bounds checks. A rectangular raw array does not become an array of separately allocated rows.
Automatic C-array lifetime follows C99; it is not identified with a graph Array. The former lowering of bare L1 `[]:`
directly to a C array is an implementation state to remove.

<a id="lowlevel-abi"></a>
## 21. Casts and C ABI

`cast: (T) expression` emits an explicit C cast, not an L3 checked conversion. `c.name` is an explicit foreign C symbol. `foreign: Name` requires a type definition in an included C header; `external` and `prototype` describe export and declaration, while `include` and `predef` select explicit dependencies. A `foreign` record names the header that defines the type: the receiver prints that `#include` and never a body; the record's fields are facts for the LMX side, and a foreign scalar states its kind and size, which the receiver checks with a C99 compile-time assertion; a foreign scalar is therefore an integer type, signed or unsigned, because C99 has no integer constant expression that checks the kind of a floating type. An element of `prototype:` is a named Structure read like a method's DATA: its declaration fields are the parameters in order and `return: T` is the result; without `return:` the result is `void`, and an empty list prints `void`. The receiver prints `T name(parameters);`. A bare `[]:` field of a C record is a language Array (§20), not a C array. Header source `name.h.lm1` emits `name.lm1.h` and permits declarations without executable bodies. A by-value field needs a complete C type; a pointer permits a forward declaration.

<a id="lowlevel-expression"></a>
## 22. Expressions and control

L1 lowers C arithmetic, logic, bitwise operations, `++/--`, and ordinary control flow. Source `=` in a comparison becomes `==`; assignment is `target := expression` (§19). `target: expression` is the same Frame as `target(expression)`, a call, because the clean graph keeps no written form ([grammar 2.2](../../html/LMX_grammar.en.md#empty-colon): `f: ()` is `f(())`). `switch` permits C fallthrough, unlike L3 `match`. L1 `throw/catch/finally` with a machine service payload does not define typed L2/L3 failures.

<a id="lowlevel-sync"></a>
## 23. Synchronization

L1 does not define the structural `synchronized` receiver. The kernel uses explicit machine and foreign atomic operations; `volatile` is not atomicity. The `synchronized` contract belongs to [L2](L2_spec_en.md#lowlevel-sync).

<!-- receiver-integration-2026-11-22 -->
<a id="receiver-library-l1-boundary"></a>
## Boundary for the new L3 receiver library

The new functional receivers remain L3/library algorithms over ordinary graph
records and calls. Their L1 lowering does not introduce special lambda,
container or curry opcodes, a second program graph or native program fields.
Where explicitly compiled, generated callables lower to real methods with
their established typed ABI. `satisfies` is the current name of the admission
mechanism. See [L2 integration](L2_spec_en.md#functional-receiver-abi) and the
[kernel integration](kernel-implementation.en.md#receiver-kernel-integration).

<a id="unified-20261122"></a>
## Lowering of current derived types

Lowering consumes the complete head and resolved full type from the same common path as interpretation. It may specialize actual dense layouts or direct calls when proven, while preserving dynamic admission, missing actuals, computed defaults, declared exits, and the source graph. []T and @T are TypeRef-valued type constructors, not alternate prefixes. No payload is read from uninit:T, and an accepted array requirement does not change its actual stride. See [the current unified contract](CORE_SEQUENCES_REGEX.en.md).
