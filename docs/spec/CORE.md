# LMX core architecture

**Array assignment and declaration, 2 December 2026.** An Array declaration creates its own instance descriptor in `value`; there is no `uninit:Array`. `A := B` copies admitted elements into A's existing `storage`. It preserves A's descriptor, `parent`, TypeRef, `length`, storage address and reserve; it neither aliases B nor silently resizes A. Shape/admission checks and the required RHS snapshot precede stores. An explicit allowed resize of a dynamic Array is a separate operation. References are passed as pointers.

If every axis length is specified at creation, storage for the complete fixed extent is allocated immediately; the Array has no capacity and never changes size. A zero extent is still specified. Any unspecified axis makes the Array dynamic; its reserve is proportional to the explicitly specified axes under the allocation policy. Initializer length and `capacity == length` do not turn a dynamic Array into a fixed one. Creating an Array does not promise zero values for unspecified primitive elements.

Every Array TYPE occurrence, including the target type in `@[]T`, obtains the shared canonical type descriptor. Constructing a typed pointer TYPE also obtains its canonical descriptor and retains the target TypeRef. The `type` field has an actual target; this is not deferred until an Array instance exists. A pointer declaration alone does not create that target instance. The shared TYPE descriptor and the instance descriptor in `value` are distinct. [Declaration](ARRAY_STORAGE.en.md#array-declaration) · [Fixed and dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic) · [TYPE materialization](ARRAY_STORAGE.en.md#type-materialization).

`lmx` is the distinct **lmx-link** type: a reference to the existing Array that represents an LMX Structure, not that Array value or an ordinary pointer type. A bare Structure mention is such a link. `@link` yields an ordinary pointer directly to the target Structure, not the address of the link record and not a double pointer. The link and that pointer have the same `value` — the target Structure address — but different types and translation rules. A reached nonoperator lmx-link retains its target as a group within the current expression, including after computation; `@link` explicitly passes the Structure whole. Named and anonymous groups are LMX Arrays. [lmx-link](LMX_semantics.en.md#lmx-link).

Typed pointers to structural data support target field access, indexing and calls. Assignment has its own contract, determined by the actual RHS type. Assigning an address to a pointer uses the existing conversion table and `satisfies` on that address. A numeric RHS is an address candidate: zero passes the same check, bare `@` admits every numeric address, and `@int: p; p := 16384` checks address 16384 for `@int` rather than rejecting its numeric spelling or writing 16384 into the target int. Addresses are stable and the TypeRef before `value` supplies the addressed value’s type. A pointer-valued RHS retains its TYPE. Failed address admission does not trigger a second interpretation as target assignment. When the target-assignment contract consumes an Array value through a pointer to Array, it copies elements into the existing target storage without replacing the descriptor. A bare lmx-link used as a value retains its group boundary; `@link` supplies the target pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

**DATA-frame contract, 2026-11-30.** The selected CODE still takes DATA and expected arguments from its actual `parent(C)`, including `0`. At any depth a call reuses the applicable active DATA frame while retaining separate CODE locals/control/result. The existing argument mechanism runs again over these places; explicit actuals update them, omitted actuals preserve established values/descriptions, and no old DATA values are restored on return. Signatures, arity and optional inputs are unchanged; there is no requirement to supply every DATA field. Recursion uses the same rule. CODE contains no nested function declarations and does not implicitly expose non-dynamic CODE locals. [Normative contract](LMX_semantics.en.md#retained-data-frame) · [Raw graph and primitive arena records](LMX_semantics.en.md#pure-graph-and-execution).

The active kernel milestone completes one graph, Message, `satisfies`, the receiving `test`, the primitive conversion table reachable in each Message, and every project script on L3. First finish grammar, parsing and Expression grouping. All builds exclude `third_party` through kernel acceptance. Full runtime SLJIT and the remaining integrations follow. [Kernel acceptance](kernel-implementation.en.md#interpreter-jit-stages) · [Interpreter and JIT](INTERPRETER_AND_NATIVE.md#kernel-before-jit).


**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

> **Repository note.** This file is the edition of 2026-11-21, transferred verbatim from the author's
> documentation packet (it lay in `docs/new_parts/newdocs/` and was removed there as a duplicate on the author's
> order of 2026-11-21). Later normative corrections, including the TypeRef ABI,
> are integrated below; this is no longer a byte-for-byte copy of that historical packet.
> The implementation state of this repository is recorded in READ.ME (historical repository reference `../../READ.ME`), the
> [current implementation contract](kernel-implementation.en.md) and the current pipeline (historical repository reference `../../steps/current.md`), not in this map.

This is the architecture map for the standalone English documentation packet. The
[L2 specification](L2_spec_en.md), [L3 semantics](LMX_semantics.en.md),
[grammar](LMX_grammar.en.md), and [kernel implementation contract](kernel-implementation.en.md)
define the detailed contracts. The accepted requirements and supplements are
integrated into these documents.

This map describes the required architecture. Repository checkpoints, binary hashes,
and old PASS/OPEN receipts are not evidence of the implementation state of this
packet. Acceptance of the rewritten documentation and acceptance of a runtime
implementation are recorded separately in [REVIEW_NOTES.md](REVIEW_NOTES.md).

## 1. Engineering boundary

L3 is the graph-level language. L2 adds machine operations and C99 interoperability.
An L3 graph can be interpreted or translated through the L2 implementation path.
A machine-only L2 operation does not become interpretable L3 merely because its
native address is available.

The hosted implementation materializes LMX machinery through the selected L1/C99
substrate. The source graph, namespace rules, and LMX contracts determine the
language. Generated L1/C is an implementation artifact; it is not a second
source implementation or the semantic definition of L3.

The program consists of the complete Lmx graph and a binary containing its
compiled native methods. There is no additional persistent program part holding
a second DATA image, callable graph, or expanded source. R0's compiled form is
an ordinary C method with a local pointer to the R0 graph. Interpreter execution
also uses this binary R0; it is not a separate graph-only launch without a binary
entry. Ordinary activation, arena, scheduling, name, and call-table state remain
runtime mechanisms rather than another representation of the program.

One parser builds the complete written receiver–arguments structure. Interpretation
and translation then apply the consumer's role and contract. A bare reference, a
call Frame, a declaration receiver, and an operator position are told apart by the consumer's role and the contract of the resolved
head, not by the parser: a call and the declaration of a Structure are one record, and `Producer()` calls in the role of CODE and declares a
Structure in the role of DATA. There is no parser branch for each receiver name and no
independent expression parser.

The walker recognizes a simple word head by its canonical pointer; composed heads use the common
expression/head resolver. After resolution, accesses use graph addresses and admitted correspondences.
A node's name lives in the address-to-name table and is not used during execution: the table serves
printing the graph as text and the input boundaries, and equal names share one string of the common
name table. The name table is not a permanent map of runtime
variable bindings. Prepared native dispatch does not repeat source-name lookup
merely to make a known direct call.

## 2. Physical graph and identity

### 2.1 Source graph and namespace

**Every receiver remains in the source graph as written. All semantic computation
and transformation takes place in namespace. Terminal primitive declarations are
also in the graph, represented directly as `{type value}`.**

This is a complete literal source graph. Terminal primitive representation is
part of that completeness, with the Structure cell pointing at the represented
leaf. `for`, `if`, `merge`, `copy`, `import`, and every other receiver remain
written structures. Ordinary explicit graph assignment can replace them; the
existing compile/endturn restart mechanism handles executable changes where
recompilation is needed.

P0 preserves Frames, grouping, argument order, and lexical nesting. Binding,
expression evaluation, argument processing, import, copying, and composition do
not replace source receiver records with their computed results. A computed RHS
remains a written form. Serialization reconstructs a terminal primitive declaration
from its value record and name; it preserves other written receiver records.

A runtime operation can allocate the values and graph nodes required for its result. Its source record remains in the graph. An explicit path selects a place of the clean graph, and every place has a type. `S\x := v` is a write into the clean graph: the field receives the value and keeps its declared type. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. An assignment stores a value into the selected place and does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`, native L2 does not do this automatically, and such a store checks no modifiers. A store by index is the physical write by the array rules: the value is assigned into the cell as is. The next traversal interprets the new content. An assignment to an activation's own local is a write of a frame variable: it updates its frame and is not published to the graph. LMX `const` protects the binding in that frame or namespace. [Graph assignment](LMX_semantics.en.md#graph-fragment-assignment).

A Structure is an ordered collection of fields holding references to values.
Lexical nesting forms a forest, while stored references may add sharing and cycles.
Placing a reference in another container does not reparent its target;
`sys\changeParent(@Struct, @Parent)` stores a new parent, and `moveField`
moves a Structure in the lexical tree. Names
belong to the existing address-to-name representation; they are not extra
fields inserted into every value.

### 2.1a Links, slots and declared Array elements

`lmx` is the distinct lmx-link type referencing the Array of an existing LMX Structure. Copying a link value under a consumer that accepts it preserves the target address without creating another parent/length/storage header. `@link` produces an ordinary pointer with that same target address; it does not address the link record. `[]lmx` is an Array of link values. `[]int` stores ints directly, and `[]@` stores raw void-pointer addresses. The declared lmx-to-`[]@` admission exposes the target address-array view; it does not identify the link type with an Array or ordinary pointer type, and does not permit reverse implicit narrowing. Array pointers support their targets' operations while preserving their type and group boundaries. Names remain attached to storage-slot addresses.

### 2.2 Value records and the arena

An arena contains a stream of typed records. For an initialized value, a direct
TypeRef immediately precedes its payload. This pointer-sized reference addresses
the canonical immutable system Structure describing the complete normalized type;
it is not an integer counter or table index. For scalar and pointer types that admit absence, `uninit:T` consists of a TypeRef to
the absence description alone: `sizeof(value) = 0`, with no reserved T payload.
The prefix width is `sizeof(TypeRef)` and both prefix and payload alignment are
maintained by padding before the prefix or between records. Physical access comes
from the type description; ownership ranges do not infer type. See the
[detailed TypeRef contract](TYPE_REFERENCES.md#type-reference).

[P01 is resolved by the author](implementation-notes.en.md#uninit-layout-conflict).
Assigning 5 to an explicit graph field holding `{uninit:int}` is impossible:
the record has no value place, and the translator and the interpreter reject it.
A field declared with a value takes it: with `int: i -1`, `S\i := 0`. Frame-local
initialization still changes only the selected execution place.

Chunks can be added without moving value records. The arena's mark/revert and
ownership-attachment operations retain their [L2 contracts](L2_spec_en.md#value-record).
One Message owns one logical arena, which may consist of several chunks. An
ordinary reference does not acquire a longer lifetime merely because another
namespace can see it.

A model is checked through `satisfies`. A normalized complete type description
may retain its model requirements without creating a different C layout for each
model. Merely admitting an existing ready value under a receiving model neither
retags it nor changes its canonical descriptor. Primitive cells,
reference cells, descriptors, and typed backing each retain their own access
contract.

### 2.3 Structures and variable-length Arrays

The common `Lmx` descriptor contains `parent`, `length`, and `storage`.
In the clean graph, `parent` and `length` are logically determined from the
written source relationships; the remaining contents are represented through
the Structure's array of pointers. This explains their origin, not a rule that
header fields have no storage or must be recomputed from source text on every access.
Native descriptors are found through the arena table `{Structure address → native implementation descriptor}`,
built like the name table; these are the call tables, and the compiler adds nothing to the compiled
Structure. Only dynamic Array instances have capacity; their reserve uses an optional arena association when it exceeds length. At equality no extra reserve descriptor is needed. Fixed Arrays have no capacity. Rank and written extents belong to the canonical type description,
without refinement from initializer rows or reserve. No header field is added. An lmx link admits the wider `[]@` requirement; an arbitrary `[]@` does not implicitly become lmx. This shared address-array view does not remove the lmx arena-record invariant. A numeric `Array<T>` holds actual T elements.

Fixed and dynamic Arrays use the same primary descriptor layout, not separate Array/List kinds. Fully specified extents allocate fixed storage immediately without capacity. Incomplete extents select dynamic allocation and reserve. Only explicit dynamic reserve/resize may move backing; ordinary Array assignment preserves both the descriptor and its backing address.

Adjacent dimensions combine into one linear index. Interpreted L2 and L3
check the reached final element under the common Array contract; native L2
does not add an automatic bounds check. Deliberate raw negative offsets use
the pointer contract, not an alternative negative-Array-index rule. An L3
Array-element reference uses the descriptor and index under its existing
contract, rather than retaining a stale backing-storage address. An L2 pointer
remains a raw address under its existing lifetime and memory contract.

`a[i][j]` indexes a rectangular Array. `a[i]\[j]` follows ordinary indexed Structure fields through their stored
references; it does not introduce another array-of-arrays entity. `S\[N]field` selects the Nth occurrence of a declared name in DATA; it is
a different operation from either Array-index form.

`sys\descriptor` returns the actual header-field addresses for an ordinary
Array/Structure. Its more specific canonical system-TYPE contract returns the
same immutable type description when given TypeRef, including
`sys\descriptor(typeof(obj))`. This branch does not recognize user objects by
field-name resemblance. Writing a length field does not allocate backing. `sys\resize`, `sys\reserve`, and `sys\capacity`
perform their documented storage operations. `parent`, `length`, and
`sys\storage` read their corresponding values; `sys\native` queries the call
tables. No-argument forms use the current data role where that role exists.

## 3. Callable graph representation and activation

### 3.1 Structural call and lexical context

A callable is an ordinary Structure `C` selected for execution as CODE. Every call takes its DATA and result description from the invoked target’s `parent(C)`. Explicit actuals fill the target’s inputs. A modifier in DATA preserves the root declaration role of its contents. [DATA traversal and namespace](LMX_semantics.en.md#data-root-declaration-execution).

| Form | Executed Structure | Explicit actuals |
| --- | --- | --- |
| `call(@C)` | C | None |
| `call(@A @C)` | C | The supplied actual-argument Structure A |
| `C()` | C | Empty written tail |
| `C(args)` | C | Written actuals admitted by the common algorithm |

The parameters of `call` are `args` and `code`. Its one-argument form requires
`code`; its two-argument form requires both. `call` executes the selected
Structure itself and does not search for a child named `code`.

A call does not substitute a separate DATA object. To obtain another combination
of data and code, construct the required structural relationship first under the
normal declaration/copy/composition rules. `NewContainer: ExistingCode` merely
stores a reference and leaves the referent's `parent` unchanged.

`node` is the existing lexical operation for the selected method occurrence.
It is fixed during that activation; entering a nested control body does not
rebind it to that body's immediate parent. Neither a dispatcher nor a stream
consumer substitutes its service context for the program's lexical context.

The special builtin name `data`, a separate DATA argument of `call`, `fncall`,
and executable `sub`/`fn` definitions are withdrawn. `data` remains the name of
a semantic role and may be an ordinary user name.

### 3.2 R0 and return

Program startup always starts R0 as an ordinary L3 Thread beneath the stub parent
and executes its CODE from the beginning. R0 has no DATA and no user actual
arguments. It receives no artificial `D = C`, empty DATA Structure, or synthetic
`data` field. Internal Thread launch parameters and access to the graph remain
runtime details, not user signature inputs. The Thread's parent relation does not
create a source-graph DATA parent.

The common activation mechanism skips only the absent DATA/input pass. R0 keeps
ordinary CODE namespace preparation, local variables, arbitrary ordinary calls,
dispatch, cleanup, and exits. Reached executable declarations and resolved
receivers use their common contracts; a form passed to a DATA-consuming argument
uses that argument's ordinary receiving contract. No `Main` discovery, selected
service function, alternate source profile, or automatic invocation of every
declared Structure replaces startup. A named test case is an ordinary call made
after R0 has started. If the stub parent has arguments to deliver, it sends an
ordinary message to R0; they are not actuals of a root call. See the
[implementation sketch](kernel-implementation.en.md#root-activation) and
[derived review cases](REVIEW_NOTES.md#open-questions).

A result is described by `return` in DATA. This declaration assigns no result
and creates no shared mutable result cell for recursive calls. In CODE,
`return` is the return receiver. Reaching the end of code does not synthesize
a return. A structural call can supply a value when its DATA describes the
result.

### 3.3 Namespace and places

Each invocation has separate CODE-local state. Its actual DATA places reuse the applicable active frame or are created from the ordinary sources if that frame is absent; the existing argument mechanism runs in either case. Arbitrary branches and graph references are not
walked as an entry-time initialization pass. Actuals suppress the defaults
they replace. Unused computed inputs do not execute.

The binder resolves a name to a logical place:

| Case | Meaning of the place | Effect of an allowed write |
| --- | --- | --- |
| Explicit actual, own initializer, autofill | Own activation place | Changes that place |
| Transparent caller binding | The caller's existing local place | Changes the caller's place immediately |
| Shared active DATA, including recursive calls | Existing DATA argument/working place | Changes that place immediately; return does not restore it |
| Active outer lexical DATA | Existing place of that owner | Changes the outer place immediately |
| Source fallback without an active owner | Own working value/description | Changes the fallback copy |

For an own declared place, the order is explicit actual, own ready value or
initializer description, same-name caller autofill permitted by the receiving dynamic declaration, then the normal
uninitialized state and requiredness checks.

For a used external name without an active own declaration, the visible receiving declaration controls whether the caller namespace participates. Unmarked receiving names stay lexical. A visible dynamic declaration in a lexical ancestor outside the current DATA/CODE permits the immediate caller-local place; ordinary lexical resolution then preserves the applicable active DATA owner; only source fallback without such an owner supplies an own working value. A dynamic declaration in current DATA or CODE is an own formal/local instead.

`x` retains its LMX type T on every path. A hidden native `T*` used to transport
a caller place does not require `\x` in source code or add a pointer level to
the user variable. `x`, `x := value`, and `@x` act on the selected logical
place. A temporary plus copy-out is not an implementation of the transparent
place contract.

For a dynamically permitted receiving name, reachability through A → B → C remains available even if B does not consume
the name. If B owns a copy, C can receive B's place; if B already denotes A's
place, forwarding preserves that selected place. A new caller at `yield`
resumption does not rebind the suspended invocation's dependencies.

### 3.4 Receiving dynamic and visibility

The receiving declaration opts into dynamic lookup. An ordinary caller field needs no modifier for reading or own-place filling. A direct dynamic write to a selected caller place requires `dynamic` on that source field and the same conditions that permit the corresponding lexical write. Without a visible receiving `dynamic`, name resolution remains lexical and an ordinary empty input is not filled by a same-named caller field. The caller namespace overlays lexical sources only for admitted dynamic receiving names; the common resolver and ordinary place ownership remain unchanged.

`dynamic: int: x` is an ordinary typed declaration permitting contextual binding. `dynamic: x` simultaneously declares a place with a computed type and permits dynamic binding; **there is no separate non-dynamic form of that computed-type declaration**. In the actual DATA/parent it contributes a formal argument position; in CODE it declares an own local place. Reflection, signature matching and partial retain that position, its source declaration and ordinary type computation from the admitted actual/selected source. They neither omit it nor silently substitute `@`. This is distinct from computing the value of an explicitly typed variable and from ordinary generic/type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Native L2 uses the type information it needs without a mandatory check at every use. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

An applicable active lexical DATA place is retained even when its source record has no initializer. For a new own place without that source, filling uses explicit actual, then its own data/default, then permitted dynamic filling, then ordinary uninitialized-state checks if every admitted source is absent. Filling an own typed or computed-type place does not make it an alias. A visible dynamic declaration in a more distant lexical ancestor can describe an external name, outside the current DATA/CODE: there the immediate caller place may be selected transparently, or retained fallback supplies its own working value. Moving that declaration into current DATA or CODE gives an own formal/local under the same rules. Dynamic lookup never extends a place's lifetime.

Explicit arguments, lexical access, node and graph paths retain their contracts. The original `dynamic` receiver stays in the clean graph; a physical path through its record is `S\dynamic\x`. There is no separate source export flag or second graph of permission flags. Source `dynamic` permits direct dynamic writes only; it does not filter ordinary dynamic reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.

**Modifier change; ordinary calls and places.** Receiving dynamic permits lookup. Source dynamic permits a direct dynamic write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source dynamic. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. An assignment does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`. This inverts the old modifier policy without changing call selection, namespace/frame construction, place ownership or the common resolver.

Only declarations introduce names into the namespace, including named Structure declarations in DATA. DATA variables, const, named Structures and callables become visible from their declaration onward in their DATA scope and below. CODE locals remain within that activation and its nested control blocks; bare-name two-way visibility is removed. A name is visible at a use when the walker has passed its declaration by the time that use is reached. The walker passes the whole DATA of an owner before it calls its CODE, and the translator builds the code accordingly; so a method may call by its short name a sibling method described later in that DATA. A reference atom inside DATA, such as `A: B` before the declaration of B, does not get the later B. A nested declaration
shadows the outer same-name declaration. A repeated declaration at the same
level uses the existing place: a reached RHS is still evaluated and admitted,
and an absent RHS does not clear the value.

An early use before a later own declaration can resolve through the ordinary
outer context. A pre-scan of future declarations must not suppress that use.
After the inner scope ends, the previous outer binding is visible again.

The [negative declaration control](LMX_semantics.en.md#inline-declaration-control) declares `missing` without an actual, initializer, or available lexical/caller source. Ordinary int admission rejects `uninit:int` when that value is consumed. The positive frame-value control keeps a source-graph declaration uninitialized while its active lexical DATA place supplies a value without an actual. An empty graph record does not cancel that binding.

## 4. Declaration, assignment, call, and admission

### 4.1 Source forms

A bare atom reads a value or reference. It does not invoke a method. An explicit
Frame invokes its resolved head in CODE; the corresponding structural form
declares in DATA. A failed call is not reclassified as an assignment.

A place declaration is written by its receiver, for example `int: i 5` or `@: ptr`.
`@: ptr myModel` declares a void pointer to `myModel`. `@Model: ptr myModel`
declares a pointer to the same Structure and requires its target to satisfy `Model`. The outer-head form
`i: int: 5` does not declare the primitive place i. Ordinary structural
declarations do not become assignments to their names.

Known writable places use `:=`. A reference variable may be assigned a new
reference; an intrinsically constant structural declaration is not made into
a variable by this syntax. Repeated DATA declarations remain separate
occurrences, whereas a repeated CODE declaration uses the corresponding
activation place and retains its RHS/admission/write behavior.

### 4.2 Named signatures and structural templates

`Name :: DATA` is the ordinary signature operand: its left occurrence names the declaration and its one right DATA description gives the positional call signature. It creates a constant signature name, not an executable method. For example:

~~~lmx
SumSignature :: (int: first; int: second; return: int)

SumContext:
    int: a
    int: b
    return: int
    sum:
        return: a + b

@SumSignature: sumPtr SumContext\sum
~~~

A subsequent `sumPtr(first := 2; second := 3)` maps the public signature names
to positions and then to the candidate's `a` and `b`. Named passing does not
rename the candidate or change RHS effect order.

`satisfies` checks used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor's conversion table. A child actor inherits that table. A specified `test` executes after interface checking and supplies the analytical part of typing. The result is cached, including results established during compilation. Compiled L2 calls `satisfies` afterward only when user code explicitly requests it; the interpreter and native L3 perform maximal checks.

The requirement determines how fields are matched:

| Requirement | Compared material |
| --- | --- |
| Ordinary structural model | Fields used by the receiving expression, matched by name |
| Named signature | Number and ordered types of explicit inputs, plus presence/type of result |

Input names, initializers, method-body trees, and other non-input DATA do not
become signature identity keys. Defaults, requiredness, throws, and hidden
binding retain the actual candidate's contracts. A template does not supply
missing fields by merely being checked.

### 4.3 Declaration-form actuals

A receiver declaration passed as an actual is read as DATA and retained as a
form, according to the [declaration-argument rule](LMX_semantics.en.md#declaration-arguments).
It is an ordinary Structure actual, not a call executed during passing or a form
eagerly reduced to its initializer value.

Without an outer named assignment, the declaration is supplied to the current
positional input under ordinary admission. An outer `formal := declaration`
selects that formal and supplies the whole declaration under its ordinary contract.
The internal declared name is never searched among receiving inputs, even on a
name coincidence; it neither selects another formal nor redirects positional
supply. Only an explicit outer label names a destination. Interpreter reception
and native lowering use this same rule without a found-name/absent-name branch.
The common actual-sequence mechanism preserves expression and group boundaries. Anonymous groups are LMX Arrays; the selected consumer determines whether to obtain their values or read their fields.

When the accepted form is executed, its root-level declaration participates through
the ordinary namespace mechanism without changing physical source parents or copying
fields into the written graph.
Executing the supplied form creates or updates its declared local place. Repeated
execution repeats its initializer as specified, enabling the user `iterate`
example. The associated body uses that same place and does not execute the
iterator initializer a second time merely by being entered.
Its other source-context places remain live: an accumulating demo's `total += item`
writes that demo's `total`, while `item` is the established place in the receiving
iteration execution. This is the existing associated-body relation, not a generic
fallback copy of total or a new closure representation.

An ordinary structural Frame in CODE remains a call. The exception for a passed
declaration receiver is not a blanket rule turning calls into unevaluated DATA.

### 4.4 Target resolution and DATA filling

Resolve the explicit target first. Same-named Structures require an occurrence index, such as `S\[1]func()`; actual types do not choose a declaration. Extract its DATA variable places in their known order, including computed declarations such as `int: x f()` and excluding ordinary Structure definitions. Create or reuse the active DATA frame under the existing retained-frame rule.

The call has no actuals or one ordered actual sequence. Each expression retains its boundary. An lmx operator follows its template; an lmx used as a value is grouped within its target Array, including after computation. Producers run once when demanded. Named and anonymous groups are LMX Arrays; explicit `@Struct` supplies a whole pointer. There is no second actual reading or overload search.

Fill the known places positionally. A named actual at the current position still advances the positional counter; naming another position disables later positional supply. Unknown names, duplicate supply and excess actuals fail. The selected target retains its default, required and dynamic contracts, and active DATA values remain available to later calls with omitted inputs. CODE locals remain separate per invocation.

Checks available before effects run first. The operation's contract determines VALUE/PLACE/DATA/retained-expression consumption; unneeded occurrences are not evaluated and obtained values are not recomputed. Common `satisfies`, explicit tests and the existing interpreter/native admission rules remain in effect. Build tests still run in their separate established phase, not during graph construction.

## 5. Expressions and ordinary operator methods

The one main parser, its square subparser and the shared semantic grouper serve all receivers. P0 preserves written groups and never performs signature-based grouping. The grouper selects occurrences without executing them; the operation consumes each as a value, place or unevaluated expression according to its contract.

| Shape | Inputs |
| --- | --- |
| Binary infix | left, depth, right |
| Unary prefix | depth, right |
| Unary suffix | left, depth |

Check the bilateral template first, then the separately declared unary templates. `PRIORITY` remains explicit. A binary operation has one left and one right argument; a group or typed Array can occupy either side. A missing left operand does not change the binary operation's arity or make it prefix. The selected method consumes the grouped operand under its own contract.

A reached lmx denoting an operator follows its declared shape. A data Array retains its group boundary: with `S: 2 + 3`, `10 * S` means `10 * (2 + 3)` and yields 50. When S1 and S2 are data, the space between them in `1 + 2 + S1 S2 + 4` separates two expressions; for `S1: 3` and `S2: 5`, their results form the LMX group `(6 9)`. The remaining spaces are inside those expressions. Every group is an LMX Array/Structure; no different container or textual splice is introduced. Computed results use the same grouping rule without replaying their producers. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. The resulting multi-field group remains one occurrence; a typed Array retains its dimensions.

Ordinary LMX precedence extends C: every operation with a C counterpart preserves exactly that operation's relative precedence and associativity. LMX `:=` corresponds to C assignment `=`, while LMX `=` corresponds to C equality `==`. Additional operations extend this ordering, including right-associative power with priority 131 and its established unary boundary. `linear` is the method for left-to-right evaluation without priority comparisons at that level. Prefix/infix/suffix describe operator shapes. Short-circuit consumption and assignment's single PLACE evaluation remain intact.

`.(depth)op` passes the existing depth input. Absence preserves the selected contract; standard Array depth 0 means maximum, positive d selects d outer axes and checks the applicable rank. A custom operation can interpret its depth argument under its own contract. No automatic second lifting of selected cells is added.

`::` consumes one DATA signature description and extracts frame-variable type requirements, ignoring names and initializers for identity. A computed declaration still contributes its type; a nested ordinary Structure does not. Public `->` keeps inputs first and final TYPE as result, with several right-side TYPEs written as one group. `int -> (double int)` describes inputs int,double and result int.

[Full grouping contract](EXPRESSION_ALGORITHM.md) · [operator shapes](LMX_semantics.en.md#operand-receiver) · [signature DATA](LMX_semantics.en.md#fn-signature).

## 6. Import, copy, merge and stored addresses

Use explicit whole sources such as `copy(@A)` and `merge(@A @B)`. Copy requires one source; merge at least two; import at least one. The common actual-sequence and receiver-role contracts apply in DATA and CODE alike. Computed source material is obtained once when demanded; computed lmx continues through the common processing mechanism.

Copy copies addresses held in storage slots into distinct receiving slots. It does not copy slot addresses, clone `{type value}` records, recursively clone target graphs or reparent methods. The target remains shared. A replaced destination slot keeps its own name and leaves the source slot unchanged. A permitted write to their shared record is visible through either alias.

One merge retains its model positions, replaces admitted matching slot values and appends unmatched fields in source order. The surrounding namespace is not an implicit model. The output field stream may contain repeated names. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE; replacing a model slot within the merge is not a second declaration. Same-named ordinary Structures remain explicit indexed occurrences.

Merge deeply copies the complete used graph, including required referenced values and lexical chains to a zero parent, with one common source-to-copy map across all its admitted sources. Shared targets remain shared within the result, cycles remain cycles, and ordinary references and parent links are redirected through that map. Mutable copied material has distinct storage. Required ancestors do not become extra visible fields. A collector has its own slots and does not become a copied method's DATA merely by receiving its reference. Qualified `independent: immutable` branches retain their original physical references under the existing preflight and lifetime rules; reusable native implementation references retain their terminal implementation role. This graph-copying contract belongs to merge, not copy.

Import selects eligible root constant declarations, preserving original identities and parents. Its result goes to its surrounding consumer without a duplicate hidden import elsewhere. Ordinary groups preserve boundaries. A constructed lmx result retains its group boundary; the surrounding consumer reads its fields under the applicable field-stream contract.

A copied method pointer still uses its original parent/DATA. Independent mutable state requires explicit new records and correctly constructed DATA/CODE relationships. `sys\changeParent` changes the existing target explicitly and is visible through every alias. Copy does not create a fresh callable owner, capture frames, extend lifetimes or compile native code. Explicit arena relocation by the independent/ownership protocol retains its separate contract.

[Composition contract](LMX_semantics.en.md#composition) · [storage identity](ARRAY_STORAGE.en.md).

## 7. Message, Thread, mail, and ownership

`LmxMsg` is the closed record `{running, success, handoff_ready, graph}`.
Its graph is the language root, not a container for scheduler settings, mailboxes,
or children. `Thread` starts with the Message prefix and owns mail, scheduling,
and its single children collection. Equal prefix addresses do not turn an
ordinary Message into an executable Thread.

One executor runs a turn for a Message identity. Successful finalization publishes
prepared mail and child reservations; failure discards unpublished work without
rolling back earlier explicit graph changes. Stop requests, success, cleanup,
waiting, delivery, and entry counts remain distinct under the
[Thread/Message API](LMX_semantics.en.md#thread-message-api).

`Thread.parent` and `Thread.children` define supervision. They are not
`Lmx.parent` and do not create lexical visibility. A parent settles direct
children, each of which follows the same rule for its own children.

`post`, `send`, and `receive` share one transport. An inbox item carries its
target and donor arena together. Taking it attaches the donor under the existing
ownership contract; refusal preserves the pair. Owner-local staging/outbox and
the successful publication boundary remain distinct from the inbox monitor.

Collection follows the live graph, Message/Thread state, mail targets, and the
single children collection. Its ownership unit is an arena chunk. Retained
`independent: immutable` branches stay in their owner's arena. Adoption must
preserve the required ownership ancestry; a refused adoption preserves the
hierarchy. The explicit preparation operation for an adoption copies obstructing
branches into the adopting Message's arena without itself changing supervision.

## 8. Native execution, editing, and explicit compilation

Methods and ordinary Structures use the same execution machinery. Known
native-to-native calls remain direct machine calls with the required explicit
and hidden parameters. An activation's native locals need not carry arena
value-record headers. Hidden caller-place transport preserves the observable
LMX type and write destination.

There is no load-dirty publication cycle, flush receiver, copy-back of own
locals, automatic executable-tree copy, automatic graph-edit invalidation,
or implicit compilation on a failed native lookup. The current
[call-frame contract](LMX_semantics.en.md#call-frame-20261115) and
[editing API](LMX_semantics.en.md#edit-api) define the detailed boundary.

`sys\compile(@S)` takes the address of the named Structure `S`. It explicitly checks/prepares the selected graph, translates through L1/C, runs its required
build/test phase in interpretation mode on the graph being accepted, and only after the tests pass invokes the host toolchain and installs
successful native descriptors in the call tables. That check phase may execute
checkers and their candidate calls; compile does not launch the selected graph's
application entry. `sys\translate` produces L1 text and diagnostics, and
`sys\check`/`sys\checkL3` return diagnostics; these check/translate operations
do not execute application code or `test` merely to obtain a source representation.

A successful compile does not rewrite already compiled direct callers. Compile
the required unit when those call sites must change. `sys\endturn` unwinds
registered finally blocks to the ordinary turn boundary; catch does not intercept
it, it does not return to its call site, and it does not itself compile, detect,
or publish edits. The documented compile-plus-endturn boundary controls when
the update is guaranteed for the next entry.

Serialization of a selected Thread includes the needed arena/call-table state.
Same-platform native restoration uses module/entry identity under the existing
serialization contract rather than serializing raw host code addresses as
portable program semantics.

## 9. Translation and acceptance surfaces

This archive is accepted as documentation using its own relative links and
normative examples. It does not require the repository's document generator,
a paired Russian render, or a compiler bootstrap just to inspect the contracts.

Implementation acceptance applies focused cases to the relevant parser, namespace,
copying, calling, and native/walker paths. A successful translation is distinct
from linking, reached execution, expected refusal, or actual self-replacement.
Record the observation that a test establishes.

For binding changes, exercise native→native, native→walker, walker→native, and
walker→walker where applicable. Check values, types, addresses, initialization
state, and write destinations. A check of one returned integer cannot by itself
establish all of those contracts.

For field streams, check source preservation, separate input/output counts,
lmx expression boundaries, empty output, explicit grouping, shared targets, and the
absence of destination-as-model behavior. For declaration actuals, check retained
DATA forms without execution during passing, positional supply despite an inner-name
coincidence, explicit outer labels, ordinary admission, repeated execution, namespace
contribution, and body access to both the created item and live source-context total.

A full self-build remains a separate implementation acceptance: supported
L3/L2 sources produce G1, then G1 produces G2, with actual source/toolchain/
artifact evidence. The documentation rewrite makes no claim that such a run
was performed.

## 10. Document map

The detailed core library contracts are part of this specification:
[generic operations and profiles](GENERIC_OPERATIONS.md),
[generic equality/unique](GENERIC_EQUALITY.md),
[monadic constructors and bind](MONADIC_OPERATIONS.md), and
[receiver/operand lowering](OPERATION_FORMS.md). They include full reference
algorithms and acceptance observations rather than relying on external plans.

| Concern | Primary document |
| --- | --- |
| Physical records, descriptors, arenas and ABI | [L2_spec_en.md](L2_spec_en.md) |
| Parser, Frames, levels and grouping | [LMX_grammar.en.md](LMX_grammar.en.md) |
| Roles, namespaces, calls, admission and runtime semantics | [LMX_semantics.en.md](LMX_semantics.en.md) |
| Shared runtime implementation algorithms | [kernel-implementation.en.md](kernel-implementation.en.md) |
| Worked examples | [LMX_semantics_guide.en.md](LMX_semantics_guide.en.md) |
| Developer work and focused acceptance | [L2_L3_CODING_INSTRUCTION.md](L2_L3_CODING_INSTRUCTION.md) |
| Implementation provenance and historical distinctions | [implementation-notes.en.md](implementation-notes.en.md) |
| Requirements and acceptance notes | [README.md](README.md), [REVIEW_NOTES.md](REVIEW_NOTES.md) |

<a id="unified-20261122"></a>
## Unified types, sequences, and patterns

The current built-in facilities share one type normalizer, one actual-array access path, one call preparation mechanism, and the existing Expression ABI. Public prefix type constructors are []T and @T; general [] and @ declarations retain their different receiving requirements. Pattern values and callbacks remain ordinary structures. The directed checked-type table is permitted metadata, without a second graph or persistent environments. [Current integrated contract](CORE_SEQUENCES_REGEX.en.md).
