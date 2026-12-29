# L1 Specification

<a id="graph-records-and-execution"></a>
L1 is the intermediate representation produced when an LMX program is translated to C99. This chapter explains how L2 values and operations are represented at that step. The language rules themselves are defined by the [LMX semantics](LMX_semantics.en.md) and [L2 specification](L2_spec_en.md).

The graph retains Structures and expressions after constant folding, and executable methods receive a C representation. [§3](#lmx) describes the relationship between them. General operations on types, sequences, and callable values are covered by a [separate reference](CORE_SEQUENCES_REGEX.en.md).

<a id="scope"></a>
## 1. Scope

`l1trans` lowers `.lm1` to one C99 translation unit. L1 itself does not define arenas, `satisfies`, or graph visibility as language operations. The kernel library implements them explicitly. The self-build target is L3 with L2 insertions; L1 remains intermediate.

<a id="translator"></a>
## 2. Translator

One common parser reads LMX source. It retains names and every compound operator defined by the grammar, such as `:=`, as whole atoms. Square-bracket and `{...}` contents also follow the common grammar.

The shared grouper then establishes Expression relationships according to precedence. L1 generation consumes that result, so translation to C does not change grouping or the meaning of the written operators. [Common parser and grouper](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

The graph builder uses the common grouper and knows every kernel operator. Across DATA and CODE it folds every subexpression whose operands are known and whose built-in operations give a defined result. A finished primitive occupies a `{type value}` record. Thus `x :int (2 + 2)` yields a leaf `x` holding `{int 4}`. Both `x := 2 + 2` and `f(2 + 2)` already contain `4`. The write to `x` and the call to `f` await execution. In `f() + (2 + 2)` the remaining addition uses the call result and `4`. Variables and user operators are handled at execution. [Primitives in the graph](LMX_semantics.en.md#primitive-graph-values).

Modifier metadata does not multiply TypeRefs. For each modifier the arena stores only the addresses for which it is true; absence means false. `const` and `case` apply to direct children of their written group, not recursively to descendants. A direct `case` child with a type head is a branch, not a variable declaration; deeper declarations retain their normal role. The translator consumes these marks while preparing code. Native L2 neither reads them automatically nor checks names or tracks graph accesses at runtime.

The translator resolves names, applies modifiers and checks known requirements. Compiled L2 operates on addresses, offsets and ready values. Where the translator knows the Structure, it performs no runtime name lookup. A step by name through a place whose Structure becomes known only at runtime finds the field once, by comparing the addresses of the names, and then uses the address it found. It performs no modifier handling or automatic checks. For `const: a :int 5` the translator can substitute `5` directly in a computation. Reading `a` or its `const` modifier from the graph is unnecessary.

An explicit graph read or write in L2 becomes a memory access by address. Native L2 tracks neither reads nor writes. A newly compiled entry takes effect at `endturn` after explicit compilation. [Native L2](LMX_semantics.en.md#native-l2-addresses).

L1 resolves its C-like declarations and expressions. Prefix `@x` takes the address of C cell `x`, postfix `p@` dereferences a pointer, and `p\field` accesses a field through a pointer. Declarative `@ⁿ:` sets the corresponding C pointer depth. The historical argument order for pointer declarations in hand-written L1 is not a permanent exception: target intermediate L1 must follow the shared L2/L3 order “name, requirement, value.” Foreign C symbols use explicit `c.name`.

<a id="lmx"></a>
## 3. Lmx in L1

Structures and Arrays use an `Lmx` header with three fields: structural parent `parent`, element count `length`, and storage address `storage`. A reference points to that header. Structure and `[]@` use `void *` slots; a numeric `[]T` stores `T` elements densely. Their type rules differ: equal slot width does not permit arbitrary conversion between the containers. [L2 representation](L2_spec_en.md#lmx).

A **TypeRef** before a graph record’s value addresses its declared type description. A user Structure is its own type. Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it.

The interpreter and translator in separate L3 Threads prepare process-wide tables for primitive, pointer and Array types. The descriptors used by finished graph records must be available before compilation. Each user Structure serves as its own type in its graph. For Structures, `satisfies` checks the contents required by the consumer. [Shared descriptions and local Structures](LMX_semantics.en.md#process-type-context).

The prefix width is `LMX_POINTER_SIZE`, defined as `sizeof(TypeRef)` in C. `size_t` is used for sizes and lengths and need not have the same width. Padding precedes the prefix to align both the pointer and value. There is no second prefix field. Dense Array elements and native local variables have no individual record prefixes. [Physical layout and C illustration](L2_spec_en.md#value-record).

An uninitialized scalar or pointer description has a TypeRef without value bytes, which is different from numeric zero. An Array instance appears under the ordinary rules for filling its declared place. A supplied actual replaces the declaration’s own default; an unused default is not executed. A computed type is evaluated in the current frame before storage for that type is materialized. With no actual, available lexical/contextual source or permitted initializer, required filling fails under the common argument rules; writing an Array type alone does not invent a value. An explicit empty Array is a value. A materialized Array has its own `Lmx(parent/length/storage)` in `value`, not an `uninit:Array` payload. Creating a typed pointer description alone does not create its target Array.

### Creating and assigning Arrays

When all axis sizes are specified, materialization allocates storage for their product, including a zero product. Such an Array is **fixed**: its length cannot change and it has no `capacity`. If any size is unspecified, the Array is **dynamic**. Its reserve is proportional to the specified axes; the allocation policy determines the factor for unknown axes. Reserve belongs to the instance, while axis constraints belong to the shared type.

Only dynamic Arrays support `sys.capacity`, `sys.reserve`, and admitted resizing. When capacity equals length, the extra reserve entry may be absent. The Array remains dynamic. [Declaration and storage](ARRAY_STORAGE.en.md#array-declaration).

`A := B` copies elements into A's storage. The [rule of lengths](ARRAY_STORAGE.en.md#array-lengths) and element admission are checked before writes; the necessary right-side values are retained so overlapping Arrays cannot change the result. The destination header, parent, and TypeRef remain in place. [Element assignment](ARRAY_STORAGE.en.md#mutation).

Assignment to a pointer depends on the type of the right side, obtained once. A pointer value assigns the pointer itself. A number is treated as an address: bare `@` admits every numeric address, while a typed pointer checks the address against its target requirement. Zero passes the same check and resets the pointer. Failed admission ends the operation.

When the right side is an Array value, its elements are copied into the existing target Array. A pointer on the right is not dereferenced to obtain another interpretation. The full requirement is retained at every pointer depth; an uninitialized or null target provides no write-through place. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

### Inspecting values and types

For a Structure or Array, `sys.descriptor(S)` returns a Structure containing the addresses of its three header fields: `Lmx **`, `size_t *`, `void **`. Dereferencing an address accesses the original field; assigning a field of the returned Structure changes only its stored address. The normal restrictions remain: fixed Array length cannot change, and Array assignment does not replace a whole header. [Value descriptor](L2_spec_en.md#get-descriptor).

`type(obj)` returns the `lmx` value from the `type` field of `{type value}`. For a frame variable this is its declared type. `type@(p)` with the attached `@` follows the entire pointer chain and returns the final target type. A null pointer at any step gives `nil`. Rebinding a pointer can change the target type while preserving the pointer’s own type.

For an Array, `sys.descriptor(type(obj))` returns the [type description](ARRAY_STORAGE.en.md#type-descriptor) with element requirements, declared axes, layout and compatibility information. The initializer shape and instance reserve are excluded. The description remains available while needed.

`parent`, `length`, and `sys.storage` read header fields. `sys.native` reads the call tables; `sys.capacity` reads a dynamic Array's reserve entry or returns its length if that entry is absent. These queries create no auxiliary descriptors. A zero-argument call selects the current execution's DATA, the selected Structure's parent; CODE must be explicit. This also applies to `sys.descriptor`, including inside nested control bodies.

### Graph references

`lmx` is a typed pointer to any LMX Structure; `@` cannot say this, since `@Point` points to a `Point` only and a single `@` is a void pointer. Copying its value preserves the target without creating another `parent/length/storage` header. A **link** is another thing: the mention of a Structure by its name, the atom `Struct`; `@Struct` is the address of that Structure. Address taking follows one rule: `@ptr`, where `ptr :lmx @Struct`, addresses the variable’s place, just as `@p` addresses any other pointer variable. Postfix `@` dereferences, so `@ptr@` returns the pointer stored there. A reached data link retains its target as a group under the common expression rules. `[]lmx` stores such pointers, `[]@` stores raw pointers and `[]int` stores ints directly. [A link and a variable](LMX_semantics.en.md#lmx-link).

`[]lmx` stores pointers to Structures, `[]@` stores pointers without a target type, and `[]int` stores numbers. A Structure obtains each field name from the value address stored in its slot. A named write changes the record's value; a write through the raw `[]@` view of graph storage replaces its stored address, so field-name lookup then reads the name of the new target. Conversion from `lmx` to `[]@` is admitted; the reverse requires graph-address validation. [Reference storage](ARRAY_STORAGE.en.md#direct-storage).

In an argument list, the target of a link is processed within its own region under [the common expression rules](EXPRESSION_ALGORITHM.md#expression-data-group). Use `@ptr` for the place address of a variable `ptr` and `@Struct` for the directly named Structure’s address. An Array pointer supports Array operations without another header; indexing alone does not expand `lmx`.

<a id="interpretable-tree"></a>
### 3.1. Tree projection

Lowering preserves the graph for the walker and `sys.toLmx`. A graph field can be selected by position or through the common name table. A typed primitive needs no additional wrapper. [L2 projection](L2_spec_en.md#interpretable-tree).

An unresolved numeric atom retains its typed spelling, including any suffix, and its own name in the clean graph; it is not made into a ready `double` in advance. When a place's TYPE is known, the spelling fills its value directly at that TYPE's precision: `x :ldouble 0.1` obtains an `ldouble` value without an intermediate `double` or second rounding. A ready value keeps its actual TYPE and follows ordinary admission and explicit-conversion rules without being reparsed from its spelling. A built-in computation can give its ready result a canonical name, such as `4` for `2 + 2`. In `Numbers: 7 7`, `(i)name` selects duplicate names; `7` and `0x7` remain distinct names.

Lowering `sys.indexof(field parent)` finds the unique reference occurrence and returns its physical
index; absence or ambiguity is an error. `sys.indexof(field index parent)` selects occurrence index,
counted from zero, and returns its physical position; a missing occurrence is an error.
Use common Structure/Array<@> addressing without an additional index table.
[L2 contract](L2_spec_en.md#system-indexof).

<a id="type-by-range"></a>
## 4. Type by range

The norm ([L2 §3](L2_spec_en.md#value-record)) stores a direct TypeRef to the
complete type before each graph payload. Arena intervals
identify ownership only; all records share one stream. A model does not create
another C layout merely through its name. Modifiers are separate from TypeRef: for each modifier the arena stores only marked addresses; an absent address means false. Legacy LmxRange classification, separate typed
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

`LmxThread` begins with the fields of `LmxMsg`, in the same order, so the Thread address equals the Message-prefix address. Tail access requires exact Thread classification. `Thread.children` holds one List of direct children outside the source graph. See [L2 §8](L2_spec_en.md#thread).

<a id="root-close"></a>
### 9.1. R0

The stub parent starts an actor that runs the launched text. The text is no actor: it
is a Message to the interpreter, and its root, R0, executes once as CODE from the
beginning; the same holds when the text is translated. R0 has no DATA or user actuals; there
is no artificial `data = code`, empty service DATA Structure, or field `data`.
Internal Thread launch parameters are not user actuals or hidden source fields,
and the Thread's stub parent does not become a source-graph DATA parent.

The common activation mechanism skips only the absent input pass. R0 retains
ordinary CODE-local declarations, calls, dispatch, and exits. A named case or
handler is invoked normally after startup; neither a `Main` name nor a
host-selected service function replaces the root. The stub sends the
parameters of the launch in the [first Message](kernel-implementation.en.md#launch-and-exit). Shutdown cascades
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
receiver form `C: args`; a bare atom is a link, not an implicit call.
Same-named Structures remain distinct and require explicit occurrence selection,
for example `owner\(1)method()`. Actual types or alternative readings do not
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
not clone or reparent the method. A leading `\` retains its actual lexical source.

The frame already contains the DATA variable places in declaration order before
actuals fill them. The common grouper first identifies separate Expressions,
then processes each group within its own region. A data link and a computed
result retain their occurrence. Every group is an LMX Structure and Array;
during runtime Expression evaluation, single-element wrappers are removed:
`(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`.
An empty or multi-field group remains one occurrence; the source graph
stores every Structure as written.
The resulting actuals fill the known DATA places in the established order.
User operators are explicitly registered in `sys.operators`. Registration describes a prefix, suffix or two-sided form and, for a unary form, the attachment side. A unary operator adjoins its operand; a two-sided operator is separated by spaces. The translator reads these registered descriptions. User operators have the highest expression-precedence class. DATA field names do not determine registration, and an `operatorPriority` marker is not used. Each side consumes at most one occurrence; an Array or group may occupy that occurrence. The same ordinary method can be called directly.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

Determine the common operation type by the ordinary rules, including contextual literal types, and supply its descriptor to the method’s type input. This automatic type argument also applies to an ordinary generic call. Supply each present operand in its own position; on every operator use reset a missing declared side to `nil` and mark it unsupplied. A written numeric zero is supplied. Pass `depth := val` last only when depth is explicit, evaluating it once in its source context. Conversion, admission and consumption follow ordinary calls. DATA `required` checks supply before entry; CODE `required` checks the current invocation when reached. There is no `isArgument` operation.

A standalone `name := value` maps to that named DATA place. If it is the current
position it also advances the positional counter; otherwise it disables further
positional supply. Unknown names, duplicate supply and excess actuals are
errors. Demanded operations execute once in the original context and order;
unused arguments are not executed to decide a target. Each call owns its inputs, CODE locals, control state and result. [Call contract](LMX_semantics.en.md#call-receivers).

<a id="dynamic-binding"></a>
<a id="context-binding"></a>
### Receiving `context` and ordinary declarations

A receiving declaration marked `context` allows name lookup outside lexical bindings. This mark suffices for reading or filling a place. A direct contextual write additionally requires `context` on the source and ordinary lexical write permission. A value from an active frame for the same lexical declaration is available even without `context`.

The `context` modifier requires a typed declaration. In `context: x :int` the type is explicit. In `context: x :T` it comes from the previously declared `T :lmx`. In `context: type(sample): x` it is the declared type of `sample`. Finding a same-named source never defines the type of `x`. Without the modifier, `x :T` and `type(sample): x` retain ordinary lexical visibility.

In the actual parent's DATA, `x` occupies an input position. In CODE it declares a local place. Signature matching, reflection and `partial` preserve the input position and its type requirement. [Types and binding](LMX_semantics.en.md#context-binding).

Supplying a typed place follows ordinary admission rules. The translator rejects known incompatibility. The L2/L3 interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Compiled L2 uses addresses and performs no automatic checks. An explicit call to `satisfies` remains an ordinary program operation.

An explicit actual fills an own input first. On omission, use the available value from an active frame for the same lexical declaration, then a ready value or retained initializer. If still unfilled, permitted contextual lookup can supply a value. Otherwise ordinary uninitialized-state checks apply.

Filling an own typed or computed-type place does not make it an alias.

A visible `context` declaration in a more distant lexical ancestor can describe an external name, outside the current DATA/CODE: there the immediate caller place may be selected transparently, or lexical resolution retains an active outer DATA owner’s place; only source fallback without that owner supplies an own working value ([DATA frames](#retained-data-frame)). Moving that declaration into current DATA or CODE gives an own formal/local under the same rules. Contextual lookup never extends a place's lifetime.

Explicit arguments, lexical access through `\` and graph paths retain their contracts. The original `context` receiver stays in the clean graph; a physical path through its record is `S\context\x`. There is no separate source export flag or second graph of permission flags. Source `context` permits direct contextual writes only; it does not filter ordinary contextual reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.

**Write permission.** Receiving `context` permits lookup through callers. A direct contextual write additionally requires the selected source place to be declared `context`. Normal type admission, `const`/`immutable`, initialization, and lifetime conditions also apply. If the write is forbidden, the operation fails.

Writes to own formals or locals remain their own. Explicit paths and explicitly passed references use ordinary write rules without requiring source `context`. Lookup retains the selected place; it does not create a fallback copy to bypass a restriction.

`S\x := v` changes a clean-graph field's value while preserving its declared type. Assignment to a frame variable changes only its working place. A physical write `S[n] := v` follows the Array rules of the selected execution mode. The translator checks type admission through `satisfies` once, when the code is compiled; the interpreter checks it on reaching the operation ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)).

<a id="private-binding"></a>
The former `private` receiver is removed. This anchor is retained only for migration; the current contract is [receiving `context`](LMX_semantics.en.md#context-binding). Remove old wrappers and adjust their graph paths rather than replacing them mechanically with `context`.

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

`required` demands an explicit argument **on every call**. A default, a previously filled DATA place, or lexical or contextual binding cannot replace that supply. The condition checks whether the argument was supplied, rather than whether a value is ready.

In DATA, the check happens before entry to CODE. When execution reaches `required: x` inside CODE, it checks explicit supply of that same input in the current call. An own CODE local is not a call input, so its initializer cannot satisfy `required`.

Unmarked inputs keep their ordinary optional, default, and binding rules. Type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph record and a filled place in an active frame are distinct. [Full contract](LMX_semantics.en.md#required-receiver).

<a id="retained-data-frame"></a>
### Common header and call-owned places

The selected CODE’s actual `parent(C)` supplies DATA. A zero parent supplies no inputs. At any depth, including recursion, each call owns its declared input places. Argument selection, admission and `required` apply to this call. Writing an input preserves the previous frame’s place and the source graph.

Suppose a common header contains `x :int 1`. Method `outer` sets `x := 5` and calls `change()`. The input `x` of `change` can receive 5 from the active frame. The alternative `change(5)` supplies that value explicitly. In either case `x := 10` in `change` leaves 5 in `outer`. If a nested method has no `x` of its own and its free name binds to that outer place, the same assignment leaves 10 in `outer`. In both cases the graph holds 1.

Assignment to an established Array copies elements into its storage by the [rule of lengths](ARRAY_STORAGE.en.md#array-lengths). Pointers can share a target. Returning performs no input write-back. Storage for returned local data is provided automatically, including `return: @x` and `return: @(right@ / 2)`. Evaluation occurs once and references to the same returned place retain their shared target.

Active outer lexical DATA owners are retained at arbitrary depth and across descendant branches. Own declarations still shadow farther owners; inactive intermediate DATA is not initialized. A saved CODE reference does not keep an ended frame alive, and an independent later call does not reuse an ended activation. A free name in nested CODE can resolve to an already reached local place in an active lexical frame, including a CODE declaration. This lexical access requires no `context`; a same-named own declaration in the callee retains its own place. Explicit values/references/addresses and passed RAW/body source contexts keep their established contracts. See the [full DATA-frame rule](LMX_semantics.en.md#retained-data-frame) and [paired witness](examples/data_frames/README.md#own-and-retained-outer).

<a id="call-frame-20261115"></a>
### Call frame

[Input ownership](#retained-data-frame) holds for calls through pointers. The target’s `parent` determines the header regardless of the pointer variable’s scope.

In two-argument `call`, `args` contains explicitly supplied material. The target's parent describes its inputs and result. On entry, the executor binds the arguments and transfers control to CODE, whose reached instructions then execute in written order.

An explicit value replaces its default source in the working namespace. A ready terminal declaration supplies its stored value. A declaration value whose every operand is known to the graph builder and whose every operator is built in is computed by the builder at the build stage, and the declaration supplies that final value; a computed initializer with a variable, a call or a custom operator remains a description until a read demands it (the author, 12 December 2026; [the note, section 2a](../../design/stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-general-and-concrete)). An unused default is not evaluated.

An explicit graph path reads stored material. A computed initializer in `field :int f()` remains its source expression associated with `field`; selecting that description does not execute `f()`. Reading the corresponding frame variable obtains the initializer under the ordinary filling rules. For `fptr :@ getFuncPtr()`, `fptr("hello world")` calls the resulting target. A bare mention does not call it.

DATA declarations are visible from their declaration onward in their lexical DATA scope and subordinate DATA scopes. Reached CODE locals are visible in their activation and lexically nested scopes. A nested call without a same-named own declaration selects that active place under the common rules; a CODE reference alone does not retain a completed frame.
A direct path such as `S\(i)field` from an available `S` can link to a later field during clean-graph construction.
CODE introduces a local name when its declaration is reached. Only a declaration operator introduces a variable: `x :int 1` creates the directly named field `x`; `int: a := 1, b := 2` creates a dense `[2]int` group whose fields are reached through `S\int\a` and `S\int\b`. A descriptor variable `T :lmx` permits `arg :T` and grouped `T:` declarations. An ordinary user Structure does not impose its own type on an unknown atom and does not declare variables by that fact alone. The namespace walk still visits declaration groups and modifiers; graph paths preserve the groups that are actually written. Repeated same-level declarations remain separate, and an ambiguous name requires `(i)name`.

<a id="shadowing-levels"></a>
A variable declaration in a genuinely nested scope creates its own place and
shadows an outer name. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition). Reaching one original declaration again in a loop or a
later call follows that declaration's ordinary initialization/update contract;
it is not a second source declaration. On leaving the inner scope the outer
place and its binding policy remain. A future local declaration does not mask
an earlier outer-name use. Same-named ordinary Structure definitions may coexist
and repeated same-level declarations remain separate; a bare-name use is ambiguous when several occurrences match, and explicit `(i)` selects one.
Explicit graph paths retain their visibility/access and do not execute a selected
initializer merely by reading its record.

<a id="inline-declaration-control"></a>
In the [control example](LMX_semantics.en.md#inline-declaration-control), the new local `missing` has no actual, initializer, or available lexical/contextual source. `seen :int missing` rejects the distinct `uninit:int` type; initializer 9 permits consumption while outer x stays 5. This is a negative control for absent sources. An empty source-graph record does not itself cancel binding to an initialized active lexical DATA place; the [frame-value example](examples/dynamic_binding/008_frame_value_binding.lm3) provides the positive omitted-actual control.

<a id="binding-executors"></a>
### Native code, the interpreter and the bridge

Lowering preserves the type `T`, owner and address of each logical place. For an owned input the value from another frame can travel as an ordinary argument. For a lexically bound free name `@x` gives the actual outer place’s address. An admitted write is immediately visible. Copying to a temporary and writing back later would violate this requirement.

Native code calls another native method directly when its implementation, types, and binding are known. For a newly created unshared own place, autofill may use the same `T` parameter as an explicit actual. A transparent caller place uses the hidden address of the caller's cell; fallback binding with an own value provides a separate place.

One C algorithm may serve these variants through adapters. An adapter retains write ownership and `@` behavior: an own copy and a caller place must remain distinguishable. Identical explicit actuals therefore need not imply identical transport of hidden inputs.

The native entry description records the actual place contract. One body may have several actual signatures and hidden-input modes, represented by the common ABI and place descriptors. The logical type remains `T`. The LMX context comes from the program call site, not service locals in C functions, bridges, or the `call` dispatcher.

An ordinary native local has no arena header `[type][value]` ([L2 §3](L2_spec_en.md#value-record)): its type cannot be read
from a TypeRef prefix before its address. The type, the access mode, the initialization state and the applicable restrictions of the place follow
the common place representation and the call contract. The three call directions -- native to native, interpreter to native and interpreter to interpreter -- give one observable behaviour: `x` has one logical type `T`, and a permitted
write changes the same logical place. For a run-time target unknown at translation the existing
mechanism of access to the permitted local contexts is kept; the raw C stack is not explored as a dictionary of LMX names,
and there is no static transitive closure of requirements.

Load-dirty, flush, publication of local frames and copy-back on exits are not brought back. A read through an
alias is not turned into a snapshot without proof that the observable behaviour under nested calls is kept.
Explicit compilation, the choice of a Thread's mode at `endturn` and the endturn boundary are kept; the absence of a native entry does not start hidden compilation; there are no permanent caches of all environments and no automatic
graph invalidation. `restrict` is not applied merely because a pointer is passed hidden or because of contextual binding: such a C contract needs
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

In generated L1 a known call, and the address of a known method, are written with the C name of the callee. That
name is a function of the callee's full path alone, so a function, its prototype and every call of it carry one name.
The translator resolves the callee once, while it writes the method; the translation of L1 to C looks up no name for a
call. The grammar of L1 is that of LMX; its meaning is chosen for the intermediate translation to C
([the author's words, 19 December 2026](../DECISIONS.md#l1-grammar-is-lmx)).

`sys.compile([@S])` supplies one entrypoint address to the receiver's single Array formal and explicitly performs clean-graph construction/checking → L1 → C → the required build/test phase (interpreted) → machine compilation,
only if the tests passed, and entry registration; `sys.translate([@S])` returns only L1 and diagnostics through the same one-Array formal. Graph writes are not tracked
for native: no automatic reset, reverse invalidation, or rebuild. For a direct A→B chain, updating A
requires compiling the unit with A and the needed B, not merely replacing B's table record.
The maintained compiler source remains L2/L3; L1/C are generated artifacts.

sys.endturn() lowers through the common system-exit mechanism with finally to the turn boundary.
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
const filter. The pure graph retains all repeated Structures and literals. For same-named fields, `struct\(index)field` accepts any expression returning `size_t`. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition).

Copy transfers **the addresses held in source storage slots** to destination
slots. It neither copies the addresses of the slots nor clones their typed
records, referents or lexical ancestors. Shared targets and cycles therefore
retain their identities and parents. A copied method still uses its original
parent/DATA. Destination slots are distinct: replacing one via an admitted
`[]@` view does not replace the source slot, although a write through either
alias to a shared record is visible through both. Names remain attached to
slot addresses. The explicit `sys.changeParent` operation changes parent;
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
change explicit copying of a value of type `lmx`, which shares the existing target; the ordinary actual-argument stream still expands links.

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

sys.toLmx of a selected L3 Thread saves all tables of its arena, including call/native, not merely
R0's fields. sys.fromLmx restores the clean graph and ready ABI-compatible binary bindings after
a same-platform restart by module/entry name, without retranslating.
External tables are not automatically attached to an arbitrary S.

<a id="satisfies"></a>
## 15. satisfies

An established correspondence maps required model fields to the candidate's actual physical fields, including differing field order. It belongs to the reception or traversal that obtained it and is retained for those reads, address-taking operations and explicit graph writes. The arena has no persistent store of these concrete field/namespace maps and no separate map for `call` or DATA; call-local places are not published.

The common kernel's required table of completed directed TYPE-pair checks is separate metadata: stable complete requirements reuse a result under the applicable type/conversion context without retaining a concrete reception map.

Different field order cannot be reduced to identity ordinals; reading, address-taking, and explicit writes to the original graph follow that same correspondence.

A variable declaration in a genuinely nested scope creates its own place and shadows an outer name. Distinct same-level declarations with the same name remain separate places; when the considered set contains more than one, bare-name access is ambiguous and explicit `(i)` is required. See [the current repetition rule](LMX_semantics.en.md#same-level-repetition). Reaching one original declaration again in a loop or a later call follows that declaration's ordinary initialization/update contract; it is not a second source declaration. On leaving the inner scope the outer place and its binding policy remain. A future local declaration does not mask an earlier outer-name use.

Same-named ordinary Structure definitions may coexist and repeated same-level declarations remain separate; a bare-name use is ambiguous when several occurrences match, and explicit `(i)` selects one. Explicit graph paths retain their visibility/access and do not execute a selected initializer merely by reading its record.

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
| `p :@int` | `int *p` |
| `pp :@@char` | `char **pp` |
| `p := @x` | `p = &x` |
| `\p` | `*p` |
| `\p := value` | `(*p) = value` |
| `p\field` | `p->field` |
| `a[i] := value` | `a[i] = value` |

The table states the target unified spelling; transitional hand-written L1 may still need declaration-order migration. An addressable target needs valid C storage. `value\field` is a pointer step; by-value C aggregate access needs an explicit C form. By the semantics, «For a pointer, `const` prevents pointer replacement; `immutable` protects its target» ([9.3.1](../../html/LMX_semantics.en.md#qualification)), and L1 lowers the same words: `const: p :@char` gives `char *const p` and protects the pointer cell; `immutable: p :@char` gives `const char *p` and protects the characters; `const: immutable: p :@char` gives `const char *const p`. In C the target's protection is shallow, not L3 deep immutability.

An ordinary Array index counts from the beginning: `array[-1]` does not select the last element. A negative offset from an element uses a suitable pointer, such as `(p - 1)@`, under its usual allocation and lifetime contract.

A negative slice bound has a different meaning. `array[-1:]` selects the last element through the [slice rule](TERNARY_AND_SLICES.en.md#negative-index). The operation's form determines the distinction, rather than the result type.

L3 and interpreted L2 check bounds for the final element. Native L2 adds no automatic check, but access must still be valid. A known invalid index may be diagnosed during preparation. Reading, writing, and taking an address share one address calculation, without hidden row descriptors or extra per-coordinate checks.

<a id="lowlevel-array"></a>
## 20. Array and raw C arrays

Ordinary `[]:` in L1 as well as L2/L3 denotes a language Array: a graph Structure on the shared `Lmx` base with typed
elements and structural `parent`. Only the explicit `c.array:` door selects a raw contiguous C array without graph
`Lmx`, arena, or hidden bounds checks. A rectangular raw array does not become an array of separately allocated rows.
Automatic C-array lifetime follows C99; it is not identified with a graph Array. The former lowering of bare L1 `[]:`
directly to a C array is an implementation state to remove.

<a id="lowlevel-abi"></a>
## 21. Casts and C ABI

`cast: (T) expression` emits an explicit C cast, not an L3 checked conversion. `c.name` is an explicit foreign C symbol. `foreign: Name` requires a type definition in an included C header; `external` and `prototype` describe export and declaration, while `include` and `predef` select explicit dependencies.

A `foreign` record names the header that defines the type: the receiver prints that `#include` and never a body; the record's fields are facts for the LMX side, and a foreign scalar states its kind and size, which the receiver checks with a C99 compile-time assertion; a foreign scalar is therefore an integer type, signed or unsigned, because C99 has no integer constant expression that checks the kind of a floating type.

An element of `prototype:` is a named Structure read like a method's DATA: its declaration fields are the parameters in order and `return: T` is the result; without `return:` the result is `void`, and an empty list prints `void`. The receiver prints `T name(parameters);`.

A bare `[]:` field of a C record is a language Array (§20), not a C array. Header source `name.h.lm1` emits `name.lm1.h` and permits declarations without executable bodies. A by-value field needs a complete C type; a pointer permits a forward declaration.

<a id="lowlevel-expression"></a>
## 22. Expressions and control

A literal that the graph still holds as its spelling is lowered as that spelling, wherever an expression stands: the
numbers and character constants of LMX follow the C99 model ([grammar 1.3](../../html/LMX_grammar.en.md#numbers)), and the
TYPE of the value is chosen before the L1 text is written. A block string and a raw string are written by their value.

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
