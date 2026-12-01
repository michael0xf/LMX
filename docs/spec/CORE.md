# LMX core architecture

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
expression evaluation, argument expansion, import, copying, and composition do
not replace source receiver records with their computed results. A computed RHS
remains a written form. Serialization reconstructs a terminal primitive declaration
from its value record and name; it preserves other written receiver records.

A runtime operation can allocate the values and graph nodes required for its result. Its source record remains in the graph. An explicit path selects a place of the clean graph, and every place has a type. `S\x := v` is a write into the clean graph: the field receives the value and keeps its declared type. `S[n] := v` is the physical write by the array rules of the execution mode. An assignment stores a value into the selected place and does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`, native L2 does not do this automatically, and such a store checks no modifiers. A store by index is the physical write by the array rules: the value is assigned into the cell as is. The next traversal interprets the new content. An assignment to an activation's own local is a write of a frame variable: it updates its frame and is not published to the graph. LMX `const` protects the binding in that frame or namespace. [Graph assignment](LMX_semantics.en.md#graph-fragment-assignment).

A Structure is an ordered collection of fields holding references to values.
Lexical nesting forms a forest, while stored references may add sharing and cycles.
Placing a reference in another container does not reparent its target;
`sys\changeParent(Struct, Parent)` stores a new parent, and `sys\moveStruct(Struct, Parent, index)`
moves a Structure in the lexical tree. Names
belong to the existing address-to-name representation; they are not extra
fields inserted into every value.

### 2.2 Value records and the arena

An arena contains a stream of typed records. For an initialized value, a direct
TypeRef immediately precedes its payload. This pointer-sized reference addresses
the canonical immutable system Structure describing the complete normalized type;
it is not an integer counter or table index. `uninit:T` consists of a TypeRef to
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
Structure. Instance capacity uses an optional
arena association only when it exceeds length; at equality there is no second
descriptor. Rank and written extents belong to the canonical type description,
without refinement from initializer rows or reserve. No header field is added. Structure and `Array<@>` are interchangeable under their common
field/index contract. A numeric `Array<T>` holds actual T elements.

Arrays and service arrays use the common variable-length allocation and capacity
mechanism. The obsolete fixed-Array/separate-growable-List distinction does not
define a second active container model. Descriptor addresses stay stable while
backing storage may move.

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
| `call(C)` | C | None |
| `call(A C)` | C | The supplied actual-argument Structure A |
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

An own place uses explicit actual, then its own value/default, then permitted dynamic filling, then ordinary uninitialized-state checks. Filling an own typed or computed-type place does not make it an alias. A visible dynamic declaration in a more distant lexical ancestor can describe an external name, outside the current DATA/CODE: there the immediate caller place may be selected transparently, or retained fallback supplies its own working value. Moving that declaration into current DATA or CODE gives an own formal/local under the same rules. Dynamic lookup never extends a place's lifetime.

Explicit arguments, lexical access, node and graph paths retain their contracts. The original `dynamic` receiver stays in the clean graph; a physical path through its record is `S\dynamic\x`. There is no separate source export flag or second graph of permission flags. Source `dynamic` permits direct dynamic writes only; it does not filter ordinary dynamic reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.

**Modifier change; ordinary calls and places.** Receiving dynamic permits lookup. Source dynamic permits a direct dynamic write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source dynamic. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. The physical write `S[n] := v` follows the array rules for the execution mode. An assignment does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`. This inverts the old modifier policy without changing call selection, namespace/frame construction, place ownership or the common resolver.

Only declarations introduce names into the namespace, including named Structure declarations in DATA. DATA variables, const, named Structures and callables become visible from their declaration onward in their DATA scope and below. CODE locals remain within that activation and its nested control blocks; bare-name two-way visibility is removed. A name is visible at a use when the walker has passed its declaration by the time that use is reached. The walker passes the whole DATA of an owner before it calls its CODE, and the translator builds the code accordingly; so a method may call by its short name a sibling method described later in that DATA. A reference atom inside DATA, such as `A: B` before the declaration of B, does not get the later B. A nested declaration
shadows the outer same-name declaration. A repeated declaration at the same
level uses the existing place: a reached RHS is still evaluated and admitted,
and an absent RHS does not clear the value.

An early use before a later own declaration can resolve through the ordinary
outer context. A pre-scan of future declarations must not suppress that use.
After the inner scope ends, the previous outer binding is visible again.

For the [control example of declaration levels](LMX_semantics.en.md#inline-declaration-control), a new no-RHS inner local is `uninit:int`:
an inline scope creates a distinct declared place but no new callable caller.
The current activation's outer x = 5 is therefore not a new autofill source,
and the stated actual caller has no x. A reached required check refuses this
absence; merely declaring the place does not synthesize 0 or copy 5. The outer
place remains unchanged. See [the derivation](REVIEW_NOTES.md#open-questions).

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

The common `satisfies` has two distinct requirements:

| Requirement | Compared material |
| --- | --- |
| Ordinary structural template | The whole tree explicitly required by that template |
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
The ordinary W/E algorithm and written form boundaries remain unchanged.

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

### 4.4 Selection and reception

Resolve the callee and its visible declarations, select using only explicit
actuals, then execute the selected variant and apply permitted implicit binding.

A candidate consists of the declaration, the argument reading, and the
actual-to-formal map. W reads the supplied form whole. E expands the immediate
fields of a single Structure argument once, when the normal conditions hold.
The readings are equal; neither has a hidden preference. Named assignment to
a formal, `f(arg := S)`, excludes E for that actual.

No admitted candidate is refusal; exactly one is selected; multiple candidates,
including two readings of one declaration, are ambiguity. Candidate checking
does not speculatively run defaults, user effects, or `test`. Already computed
actuals are not recomputed for E. The selected map is executed without a second
expansion.

The positional cursor follows the accepted rule: a named actual at its own
next position remains positional; an out-of-position named actual ends positional
counting, after which only named actuals are allowed.

The common `satisfies` supplies structural/signature admission and the required
behavioral checks. Construction checks a known candidate's interface without
running its body, initializers, or `test`. The interpreter invokes standard
`satisfies` at reached call admissions. Native code reuses valid proofs. Native L3 checks the type requirement at a use of `dynamic: x` when it depends on the actual value. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper and uses the value's actual tag. An explicitly written
`satisfies` runs in either path. Reused admission facts belong to `satisfies`
within the established operation/reception scope, not to a new persistent
namespace or resolution store.

The build/test phase runs after clean-graph construction and L1/C generation and before machine compilation,
in interpretation mode on the graph being accepted. It executes the checks reached through the ordinary build/test receiver contracts. It does
not recursively discover every nested `test` in DATA. A reached actual admission
performs its required receiving checks; a false check stops later checks. This is
not a blanket rerun on every graph mutation or native primitive store. Actual-value
conversion/range checks retain their own contract.

## 5. Expressions and ordinary operand methods

Every receiver is already parsed in Expression. The translator consumes its
existing role-aware form and shares the same semantic operation with ordinary
receiver spelling. Symbolic names use existing exact identifiers such as
`` `+`(a; b) ``; no colon suffix or new token-length limit is introduced.
The complete [operation-form contract](OPERATION_FORMS.md) includes declarations,
control, graph/Message operations, typed values and attached unary variants.
Two forms do not erase NAME/TYPE/DATA/RAW/PLACE, void, field-stream or control
results, and do not add a callable activation around `return` or cleanup.

An operand name resolves to an ordinary method. Its DATA supplies the structural
input contract and constant properties:

~~~lmx
operand_template:
    @: left
    int: depth
    []@: right
    const: int: PASS_ARGS_AS_IS
    const: int: PRIORITY
~~~

Both constant properties are mandatory. `PASS_ARGS_AS_IS` is 0 or 1; `PRIORITY`
is an independently defined constant priority. Checking the template does not
fill missing properties. The generic template does not force `return: @`:
the method returns its ordinary declared result type.

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

The middle actual depth is optional: its absence remains distinct from explicit 0.
Explicit 0 means maximum traversal; positive d selects the first d logical Array
axes and rejects d above the iterated Array rank. The selected base body receives
each cell without automatic remapping. Plain elementwise operations default to
maximum traversal; a whole `[op]` method retains its own default. Rank continues
to mean the Array axis count. [Full contract](OPERATOR_DEPTH.en.md).

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser containing the square subparser, which calls that same main parser for every expression and `{...}` region and resumes at its returned position. After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

The [Expression grouper](LMX_semantics.en.md#expression-structural-grouping) derives priority dependencies and current-level structural sequences from the clean graph. In Expression, a graph reference atom to a Structure supplies one Array value when its target fails the operand template check. Translation rejects ambiguous interpretations before effects. Other reached Structures follow the name/actual-parent rule. Reference resolution never reparents the target. A separate application adapter supplies one left reference/bundle and an Array of right references. The receiving contract selects whole-value or sequence consumption: group assignment accepts bare `copy` or its collector and snapshots RHS values before writes; three sibling RHS groups remain three Structure values. Complete scalar expression groups such as `((2))` yield one value, while TYPE/models, field collectors and returned/reference values keep their actual contracts. There is no extra conditional opening pass, new persistent flag or public two-Array operand ABI. Prefix absence remains absence; there is no automatic fold or right-to-left shift.

In prepared mode 0, demanded values are obtained once and references retain their admitted lifetime. A missing actual differs from an explicitly empty Array and follows ordinary method admission.

In raw mode 1, the same expression analysis determines the boundaries, but the
method receives original occurrences without their effects. `sys\eval(fragment)`
uses the common evaluator in the occurrence's original context. Each explicit
eval starts a new evaluation; dereference alone does not execute a fragment.
The context association lasts under the ordinary activation lifetime rules.

The method's ordinary return value is the operator result. Expression storage
adapts that value to a typed record if a later consumer requires an address;
a bare machine temporary is not misrepresented as a tagged value record.

In `@: ptr Struct`, the place `ptr` holds a void pointer to the Structure `Struct`. `@Struct` explicitly requests a
numeric address, as in `int: value 1 + @Struct`. Reference passing adds no
automatic `@`. `@x` still selects the addressed logical place by its ordinary
variable and memory contract.

Priorities and associativity follow the supported C-profile ordering; `=` is
equality and `:=` assignment. Exponentiation retains its documented asymmetric
Python-like binding. Assignment has low priority. A value dependency can demand
an assignment result before a higher-priority consumer without changing that
priority or shortening its RHS.

For example, `f(1 + v := 2 + 3)` writes 5 into the selected receiving place and
supplies one actual, 6. A standalone `f(v := 2 + 3; 6)` instead supplies a
named actual and a following actual under the positional-counter rule. A
specific occurrence executes once within one evaluation; a later evaluation or
an explicit second `sys\eval` can execute it again. Short-circuited operands
have no effects.

`sys\name(identifier)` returns the written identifier as an ordinary LMX
character Array without resolving its value. `sys\priority(name)` reads the
available operand's priority through the same resolution and properties used
for expression analysis. There is no separate `sys\operand` registration step.

## 6. Import, copy, merge, and graph relationships

All three receivers always consume ordinary CODE arguments, including when
their own written records occur in DATA. The translator and interpreter use the
same argument algorithm in every placement.

Bare source names are references; anonymous Structures are structural values.
Neither is a call. `Producer()` is an explicit call when the receiver consumes
that source, including in a DATA namespace pass. P0 still only preserves the
written record.

An anonymous Structure can itself contain explicit calls or computed declarations.
Their normal consumption contracts still apply. Grouping does not quote away
nested effects or demand early execution of every initializer; the receiver uses
the common CODE-argument algorithm.

| Receiver | Admitted sources | Result material |
| --- | --- | --- |
| `import` | One or more | References to eligible root const declarations |
| `copy` | Exactly one | A copied field stream |
| `merge` | Two or more | A composed field stream |

The destination DATA context is never an implicit source or model. The first
explicit source models only that merge invocation. Matching later fields
replace its compatible model slots; new fields append in source order.
The ordinary namespace consumer receives the completed stream. Separate merge
invocations do not overlay each other by that internal rule.

~~~lmx
Combined:
    merge(A B)
    merge(C D)
    copy(E)
~~~

The source graph retains these three receiver records. Their namespace effects
are independent operations in written order. Normal repeated DATA-declaration
rules govern coincident output names.

`import` selects only declarations that count as root const declarations in
DATA. An ordinary user Structure is constant without explicit `const`, so its
declaration qualifies. Variable fields do not qualify merely because they share
a source with a method. Source identities and parents remain unchanged.

Standalone import contributes to the current namespace. In a nested receiving
position, its stream belongs to that consumer; it does not also inject a second
copy of the imports into the caller's namespace.

A stream is not automatically wrapped in one Structure:

~~~lmx
f(copy(A))
f((copy(A)))
struct := (merge(A B))
~~~

The second form explicitly groups one structural result. Its caller still applies
ordinary W/E; grouping does not secretly force a unary signature. Arity concerns
admitted input sources, not output fields or a premature count of P0 nodes.

Copy/merge retain one source-to-copy map per operation. The complete used graph,
required lexical chains, aliases, and cycles follow that map; fields are not
copied independently. Original mutable source references are redirected to
copies. Reusable native implementation references and qualified
`independent: immutable` branches retain their existing terminal exceptions.

The consuming namespace does not redefine `node` or reparent source referents.
Packing the stream does not copy the completed fields a second time.
The explicit grouping container has its own cells, distinct from the copied
lexical owner's cells. Replacing its slot does not replace the owner's slot;
references in either container can still lead to one shared nested Structure.
Import retains original declaration and owner identity. Copy and merge deeply
copy the used graph and preserve corresponding copied owners through their map.
The graph-copy traversal does not bind or execute a copied callable merely
because it is copied, compile new code, or register a new native entry. Source
expressions still use the ordinary CODE-argument algorithm.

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

`sys\compile` explicitly checks/prepares the selected graph, translates through L1/C, runs its required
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
ordinary W/E, empty output, explicit grouping, per-operation sharing, and the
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
