# L2/L3 developer instruction

**DATA-frame contract, 2026-11-30.** The selected CODE still takes DATA and expected arguments from its actual `parent(C)`, including `0`. At any depth a call reuses the applicable active DATA frame while retaining separate CODE locals/control/result. The existing argument mechanism runs again over these places; explicit actuals update them, omitted actuals preserve established values/descriptions, and no old DATA values are restored on return. Signatures, arity and optional inputs are unchanged; there is no requirement to supply every DATA field. Recursion uses the same rule. CODE contains no nested function declarations and does not implicitly expose non-dynamic CODE locals. [Normative contract](LMX_semantics.en.md#retained-data-frame) · [Raw graph and primitive arena records](LMX_semantics.en.md#pure-graph-and-execution).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

> **Repository note.** This file is the edition of 2026-11-21, transferred verbatim from the author's
> documentation packet (it lay in `docs/new_parts/newdocs/` and was removed there as a duplicate on the author's
> order of 2026-11-21); only link targets were adapted to repository paths.
> The mandatory build order of this repository is to_fable2_fast_build.md (historical repository reference `../../to_fable2_fast_build.md`); the
> implementation state is recorded in READ.ME (historical repository reference `../../READ.ME`), the [current implementation contract](kernel-implementation.en.md) and the
> current pipeline (historical repository reference `../../steps/current.md`).

This instruction accompanies the standalone English documentation packet. It
applies the [semantics](LMX_semantics.en.md), [grammar](LMX_grammar.en.md),
[L2 contract](L2_spec_en.md), and [kernel implementation contract](kernel-implementation.en.md).
The author's requirements and accepted supplements are part of that model: the
[index](README.md#subjects) names the place of each subject in the documents.

The files in this archive are the review surface. Their relative links and
examples can be checked without running a repository documentation generator,
rebuilding a Russian counterpart, or performing a bootstrap. Runtime acceptance
requires its own measured evidence; this document does not report such a run.

## 1. Work from the accepted contract

Integrate both source forms through existing consumers, not another parser.
All receivers already reach Expression structurally. Preserve canonical names,
complete actual roles, source activation and full throws. The permanent
[generic-operation](GENERIC_OPERATIONS.md),
[equality](GENERIC_EQUALITY.md),
[monadic](MONADIC_OPERATIONS.md) and
[form-lowering](OPERATION_FORMS.md) chapters supply the complete code designs
and acceptance matrices. Validate reached execution separately from source
parsing, reference-model checks and documentation consistency.

Before an implementation change, identify the exact affected source, the current
contract, the existing shared worker, and the observable result to establish.
Determine which requirements the current implementation already satisfies.
An old checkpoint or a statement about a former implementation is not evidence
about today's working tree.

Use one writer for overlapping runtime paths and coordinate ownership of builds.
Independent document work and read-only reviews can proceed separately. Keep
unrelated work outside the change.

When two applicable requirements genuinely conflict, record the smallest example,
the two rules, and the differing outcomes. Continue independent work while that
specific decision is resolved. Do not hide a new language rule in an implementation
exception or make a test pass by silently changing its intended observation.

The two inherited review cases are derived from the common rules in
[REVIEW_NOTES.md](REVIEW_NOTES.md#open-questions). Implement those consequences;
do not turn a resolved example or an unspecified host fixture profile into another
language-approval gate. Ask the author only when applicable current requirements
actually contradict one another, with both clauses and the distinguishing case.

## 2. One source graph, one parser, and one grouper

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser containing the square subparser, which calls that same main parser for every expression and `{...}` region and resumes at its returned position. After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

**All receiver records remain in the source graph as written. Computations and
semantic transformations take place exclusively in namespace. Terminal primitive
declarations remain in the graph as direct `{type value}` records.**

The graph is the complete literal source, including those primitive leaves at
the addresses held by Structure cells. All receiver structures—including `for`,
`if`, `merge`, `copy`, and `import`—remain available as written and can be replaced
by ordinary explicit graph assignment. Do not introduce an uneditable executable
representation or a special mutation protocol. Apply the existing explicit
compile/endturn restart mechanism when an executable change needs recompilation.

The whole program is that complete graph plus a binary containing compiled
native methods. `parent` and `length` are logically determined from source
structure; the other contents lie in the Lmx pointer array and its referenced
records. Keep the ordinary stored-header contracts: this does not require
reconstructing them from text on every access.

R0 lowers to an ordinary C method with a local pointer to the R0 graph. The
interpreter also uses a binary R0. Do not replace that local pointer by a hidden
global program instance, or add a static DATA replica, materialized namespace
graph, copied executable body, or expanded program for the walker. Frame values,
source references, selected binding maps, and temporary compiler analysis serve
their specific operations; they do not form a second runtime program graph.

P0 builds the written receiver–arguments model, retaining every Frame, boundary,
and explicit group. It does not execute defaults, import names, expand composition
results, or delete a sole anonymous group. Semantic role, resolution, precedence,
and admission are applied after that structural parse.

Use the same expression mechanism in an actual, initializer, return, field, and
nested receiver. A consumer's contract determines what it requires; it does not
supply a second parser for a familiar receiver spelling.

The existing canonical-name/address information identifies a written receiver.
Prepared native calls use the admitted addresses and machine contracts. Do not
replace these with an independent opcode graph, a second source AST, or a
persistent global variable-binding registry.

Allocating a computed value or a copied graph result does not authorize rewriting
the source receiver that produced it. Explicit program writes keep their own
graph-memory contract. Namespace values and source records must remain
distinguishable in diagnostics and serialization.

### 2.1 Block boundaries

A one-level dedent closes the ordinary open level. An explicit permitted marker
can close the larger boundary described by the grammar.

A physical blank line outside protected literal/comment content completes the
whole current syntactic block through the root boundary. This is the common
level-completion mechanism, corresponding to the conceptual `-1` boundary
where a source `---` cannot itself be written. Several consecutive blank lines
are harmless.

Apply the exact rule and the [observations of blank-line closure](LMX_grammar.en.md#levels)
of the [grammar](LMX_grammar.en.md), including paired delimiters, Mix documents,
EOF, and protected text. A blank line does not invent a matching closing bracket
or silently repair malformed bounded syntax.

Verify an existing implementation before changing it. The requirement is not
grounds for a separate blank-line parser or a mandatory rewrite of an already
conforming common scanner.

In LMX examples, do not insert decorative blank lines inside a vertical block
that is meant to remain open. A blank line between completed top-level Structures
is an intentional boundary. Avoid redundant `end:` or `---` markers when a
normal single-level dedent or a permitted terminal return already expresses the
intended close.

`end: name` has its own purpose (the author's clarification of 2026-11-23,
journal (historical repository reference `../../LMX_blog/2026-11-23.md#end-purpose`)): it closes a long function that
does not end with `return` and, where it helps the reader, a long nested
function even when its last statement is `return`. After a short function, or
after a top-level function that ends with `return`, it is redundant.

## 3. Declarations, calls, and writable places

A bare atom reads a value/reference and does not invoke it. A method pointer or
ordinary Structure is invoked by an explicit CODE Frame. Dereferencing a reference
does not itself execute the referent.

The same structural form is interpreted by role:

| Form | DATA reading | CODE reading |
| --- | --- | --- |
| `A()` | Empty Structure declaration | Invoke A with an empty actual tail |
| `A: ()` | A with one empty anonymous Structure | Invoke A with the written structural actual |
| `A: B` | A containing a reference to an already visible B | Invoke A with actual B |
| `int: i 5` | A primitive declaration | Declare/update the corresponding execution place |
| `i := value` | A retained written form unless consumed by its declared contract | Write an already known writable place |

A receiver declares a place, as in `int: i 5` or `@: ptr`. The first argument names the place.
In `@: ptr myModel`, `ptr` is a void pointer to the Structure denoted by `myModel`.
In `@Model: ptr myModel`, the head requires the target to satisfy `Model`.
Both forms take `myModel` as a value. Nested `Model: Other` remains a
Frame; it is not an alternative spelling of the typed declaration's candidate.

`i: int: 5` does not declare the primitive i. A structural declaration's name
does not become assignable merely because an expression appears after its colon.
The name of a declared Structure is bound permanently with or without `const:`. Use a declared reference variable to rebind a reference in the frame. To write into the clean graph, select the field by an explicit path and assign the value: `S\x := v` gives the field the value and keeps its declared type. A bare `x := v` is a write of a frame variable and is not published to the graph. `S[n] := v` is the physical write by the array rules of the execution mode. The assignment stores a value and does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`, native L2 does not do this automatically, and such a store checks no modifiers. A store by index is the physical write by the array rules: the value is assigned into the cell as is. `S\x := (k)` is a write into the clean graph, not into an array cell, so its right side is an expression and the value of `k` is stored. [Graph assignment](LMX_semantics.en.md#graph-fragment-assignment).

Repeated CODE declarations retain initializer evaluation, admission, and writing
to the existing same-level place; they do not require another C declaration.
A repeat without a new RHS preserves the current value. Repeated DATA declarations
remain separate occurrences under the normal DATA namespace contract.

`S\[N]field` selects a same-name DATA occurrence. `a[i][j]` and `a[i]\[j]`
have their distinct rectangular-index and reference-following meanings. Do not
repair one operation by changing the syntax or storage meaning of another.

## 4. Structural call, DATA, and return

Each call form executes the selected target `C` with `parent(C)` as its only DATA. A pointer call uses the dereferenced target. `call(A C)` fills the target’s inputs from `A`. A modifier in DATA preserves the root declaration role of the record it modifies. Keep all receiver edges when following an explicit path. [DATA traversal and namespace](LMX_semantics.en.md#data-root-declaration-execution).

| Form | Actuals |
| --- | --- |
| `call(C)` | None |
| `call(A C)` | A |
| `C()` | Empty written tail |
| `C(args)` | Written actuals admitted by the common algorithm |

`call` has parameters `args` and `code`. The one-argument form requires code;
the two-argument form requires both. `call(code := C)` fixes its single actual
without an E reading. `call` executes C itself and does not search for a child
named code.

The separate DATA argument, the builtin `data` name, `fncall`, and executable
`fn`/`sub` definitions are removed. Ordinary user names follow their current
resolution contract. `node` remains the explicit lexical operation, fixed for
the current method activation; it is not a synonym for every nested Structure's
immediate parent.

To combine different data and code, establish the structural relationship before
calling. Merely placing a reference under a new container does not reparent it.
The call site, native implementation address, or service dispatcher does not
replace the selected occurrence's lexical context.

Startup always starts R0 as an ordinary L3 Thread beneath the stub parent and
executes its CODE from the beginning. R0 has no DATA and no user actual arguments.
Do not synthesize self-DATA, an empty DATA Structure, or an artificial data field.
Internal Thread/runtime launch parameters are not user signature arguments. Its
native C method holds the R0 graph pointer locally, including when the invoked
program operations use the interpreter. The stub Thread parent is not a source
DATA parent.

Use the same activation preparation as for other CODE, with an optional real
DATA parent. If DATA is absent, skip only input reception; preserve ordinary
CODE-local namespace preparation, reached declarations, arbitrary calls,
dispatch, cleanup, and exits. A named case or handler is called through those
ordinary mechanisms after root startup, never selected in place of R0. Arguments
owned by the stub parent can be sent to the running root by an ordinary message;
they do not become `call(R0, args)` or hidden formals. See the
[common activation sketch](kernel-implementation.en.md#root-activation).

`return` in DATA describes a result and assigns nothing. In CODE it is the return
receiver. Ordinary Structure calls and explicit `call` may return that described
value. End of code does not synthesize a return.

### 4.1 One invocation mechanism

Ordinary calls, reference calls, handlers, and structural execution use shared
selection, binding, admission, namespace, and result workers. Known native calls
remain direct C calls when the prepared contract permits them.

The dispatcher must retain the language caller's context. Its own service locals
must not become the source of autofill or transparent binding.

`catch` retains its handler rules: matching by failure name/scope, no execution
during the initial direct pass, normal payload actuals, cleanup and continuation,
and the established distinctions between nested and neighboring handlers.
Moving it to the common call model does not turn it into an ordinary function.

## 5. Named signatures and implements

Write a named signature with the ordinary `::` operand, a declaration name on the left and one whole DATA description on the right:

~~~lmx
SumSignature :: (int: left; int: right; return: int)
~~~

The name is a constant signature declaration. The template uses the ordinary
DATA notation. A result field makes a value signature; its absence makes a
procedural signature. It creates no executable method.

An ordinary structural template checks every part of its explicitly required
tree. If the template contains a method subtree, that subtree is part of the
requirement. Use a minimal template when only a minimal structural interface
is intended.

The signature branch of the same `satisfies` compares the count and ordered types
of explicit parameters and the presence/type of result. Parameter names,
initializer values, and implementation trees are not signature identity keys.
No separate signature-validator subsystem is introduced.

A call through a signature-constrained reference uses the public signature names to
select argument positions. Those positions map to the candidate's corresponding
parameters even if its names differ. Evaluation order remains the written order;
matching does not rename the candidate or reorder effects.

Defaults, requiredness, throws, and hidden binding use the actual candidate's
contracts and names. A default in a requirement is not copied into the candidate
merely by checking it. `return` is not an input.

## 6. Selection before implicit binding

A candidate consists of a visible declaration, an admitted reading of explicit
actuals, and their map to formals.

- W reads the supplied actual whole.
- E, where admitted, reads the immediate fields of a single Structure argument
  once, one level deep.
- `f(arg := S)` supplies an explicit named actual without E.
- The readings have equal standing. No candidate means refusal, one means a
  selected call, and more than one means ambiguity.

There is no preference for one arity, the whole Structure, or the first inspected
declaration. Two valid readings of the same declaration remain two candidates.
The selected map is used without repeating expansion during execution.

Check candidates without speculative execution of RHS effects, defaults, or
behavioral tests. Reuse an already computed argument rather than evaluating it
again for E. Run statically available shape checks before effects as required
by the ordinary call contract.

Hidden caller values do not become explicit actuals, satisfy a missing required
input during selection, rescue a rejected candidate, or restart the choice.

A named actual at the next position of its own formal counts as positional.
An out-of-position named actual disables positional counting; following actuals
must then be named. The cursor does not restart later.

## 7. Passed declaration receivers

A declaration receiver passed as an actual in CODE is read as DATA. Retain the
form as an ordinary Structure; do not execute it as a call or run its initializer
just to pass a value.

| Situation | Required handling |
| --- | --- |
| No outer named assignment | Pass the declaration Structure to the current positional input under ordinary admission |
| An outer `name := ...` names the actual | Use that outer destination and its ordinary admission; retain the form's own inner name |

Never look up the inner name in the receiving DATA/interface, even when it
coincides with an input name. There is no matched-name/absent-name branch in
either interpreter reception or native lowering. Only an explicit outer label
selects a named formal and affects the named/positional cursor. The ordinary
W/E algorithm, parser and typed-leaf representation are unchanged.

When the accepted declaration is executed, its root declaration logically
supplements the executing code's root namespace. Physical source parents are not
rewritten; no fields are inserted into source code. Each reached invocation of the retained declaration executes
it again. The first creates the receiving local, and later executions update
the same place by the normal repeated-declaration rule.

The associated body uses that receiving place. Entering the body must not
construct another independent item or evaluate the iterator initializer again.
Real nested scopes inside the supplied form retain their normal shadowing.
The associated body's source-context places remain live: `total += item` in
an accumulating demo writes that demo's `total`, while `item` belongs to the
receiving iteration execution. Use the existing associated-body context;
do not replace total with a generic fallback copy or introduce a new closure.

Do not extend this rule to every ordinary call-shaped Frame or every Structure
reference. `Producer()` in CODE remains a call of Producer. Resolution of the
head's declaration contract supplies the distinction; no hardcoded list of
`iterate`, `iteration`, `item`, or primitive receiver names is needed.

The complete examples and named-order cases are in the
[declaration arguments](LMX_semantics.en.md#declaration-arguments) and the
[required observations](LMX_semantics.en.md#declaration-observations).

## 8. Binding places and receiving dynamic

The receiving declaration opts into dynamic lookup. An ordinary caller field needs no modifier for reading or own-place filling. A direct dynamic write to a selected caller place requires `dynamic` on that source field and the same conditions that permit the corresponding lexical write. Without a visible receiving `dynamic`, name resolution remains lexical and an ordinary empty input is not filled by a same-named caller field. The caller namespace overlays lexical sources only for admitted dynamic receiving names; the common resolver and ordinary place ownership remain unchanged.

`dynamic: int: x` is an ordinary typed declaration permitting contextual binding. `dynamic: x` simultaneously declares a place with a computed type and permits dynamic binding; **there is no separate non-dynamic form of that computed-type declaration**. In the actual DATA/parent it contributes a formal argument position; in CODE it declares an own local place. Reflection, signature matching and partial retain that position, its source declaration and ordinary type computation from the admitted actual/selected source. They neither omit it nor silently substitute `@`. This is distinct from computing the value of an explicitly typed variable and from ordinary generic/type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Native L2 uses the type information it needs without a mandatory check at every use. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

An own place uses explicit actual, then its own value/default, then permitted dynamic filling, then ordinary uninitialized-state checks. Filling an own typed or computed-type place does not make it an alias. A visible dynamic declaration in a more distant lexical ancestor can describe an external name, outside the current DATA/CODE: there the immediate caller place may be selected transparently, or retained fallback supplies its own working value. Moving that declaration into current DATA or CODE gives an own formal/local under the same rules. Dynamic lookup never extends a place's lifetime.

Explicit arguments, lexical access, node and graph paths retain their contracts. The original `dynamic` receiver stays in the clean graph; a physical path through its record is `S\dynamic\x`. There is no separate source export flag or second graph of permission flags. Source `dynamic` permits direct dynamic writes only; it does not filter ordinary dynamic reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.


A transparent place uses the caller's actual cell; admitted writes and initialization changes are immediate. Direct dynamic writing requires source dynamic and ordinary lexical write conditions. Retained fallback remains an own working value. A hidden native transport pointer does not change the LMX type or add a visible reference level. Reachability through A → B → C needs no forwarding-only declarations and no static transitive requirement union. Each receiving declaration independently permits contextual lookup. A suspended producer does not rebind dependencies to a later next-caller.

**Modifier change; ordinary calls and places.** Receiving dynamic permits lookup. Source dynamic permits a direct dynamic write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source dynamic. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. The physical write `S[n] := v` follows the array rules for the execution mode. An assignment does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`. This inverts the old modifier policy without changing call selection, namespace/frame construction, place ownership or the common resolver.

## 9. Visibility and evaluation timing

DATA declarations — variables, const, named Structures and callables — are visible from their declaration onward in their DATA scope and below. CODE locals remain within their activation and its nested control blocks; the namespace walker never looks forward, and bare names do not resolve to a later
declaration. Namespace preparation does not expose future CODE locals or walk unentered branches.

A name is visible at a use when the walker has passed its declaration by the time that use is reached.
The walker passes the whole DATA of an owner before it calls its CODE, and the translator builds the code
accordingly. So a method may call by its short name a sibling method described later in that DATA.
A reference atom inside DATA, such as `A: B` before the declaration of B, does not get the later B.
R0 has no DATA: its declarations are CODE and appear as execution reaches them.

A nested declaration shadows the outer same-name declaration and may have a
different type. A same-level repeat uses the existing place. Leaving the nested
scope restores the earlier visible binding and its write and receiving-binding properties.

Before an own declaration begins, a use can resolve by the ordinary outer path.
Do not pre-scan the entire body and suppress that use because a later declaration
shares its name.

Own frame values/descriptions are independent of their source under the accepted
activation contract. References retain their referenced targets. Unused computed
inputs do not run. Once an own input is demanded and initialized, later reads of
that activation place reuse its current value; removing dirty publication does
not mean reevaluating its initializer on every read. Reaching a repeated CODE
declaration still runs its RHS and updates the same place. Separate calls and
separate dynamic expression evaluations retain their own ordinary state.

For the [no-RHS inline case](LMX_semantics.en.md#inline-declaration-control), the new inner place is `uninit:int`:
the inline scope is not a new caller, and the stated actual caller has no x.
The existing outer x = 5 remains unchanged. A reached required reception refuses
the absent value. This is a consequence of ordinary caller autofill and distinct
inner declaration identity, not an outer-local copying rule. Retain that explicit
oracle in the [derived review case](REVIEW_NOTES.md#open-questions).

## 10. Operands, priorities, and effect ordering

A user operand is an ordinary method resolved in the current namespace.
Its DATA is checked against the structural operand header. Mandatory fields are
`left`, `depth`, `right`, `PASS_ARGS_AS_IS`, and `PRIORITY`. Missing properties are not
filled by merely checking the template.

The [Expression grouper](LMX_semantics.en.md#expression-structural-grouping) derives priority dependencies and current-level structural sequences from the clean graph. In Expression, a graph reference atom to a Structure supplies one Array value when its target fails the operand template check. Translation rejects ambiguous interpretations before effects. Other reached Structures follow the name/actual-parent rule. Reference resolution never reparents the target. A separate application adapter supplies one left reference/bundle and an Array of right references. The receiving contract selects whole-value or sequence consumption: group assignment accepts bare `copy` or its collector and snapshots RHS values before writes; three sibling RHS groups remain three Structure values. Complete scalar expression groups such as `((2))` yield one value, while TYPE/models, field collectors and returned/reference values keep their actual contracts. There is no extra conditional opening pass, new persistent flag or public two-Array operand ABI. Prefix absence remains absence; there is no automatic fold or right-to-left shift.

`PASS_ARGS_AS_IS 0` supplies prepared values. `PASS_ARGS_AS_IS 1` supplies
original occurrences without their effects. The priority is an independent
constant property. The method returns its ordinary declared type, not a universal
record pointer that expression automatically dereferences.

`sys\eval(fragment)` evaluates a raw occurrence through the same evaluator and
its original context. Two explicit calls mean two evaluations. The context
association survives helper calls for its admitted lifetime but does not make
a completed activation immortal. Ordinary dereference does not evaluate source.

Use `sys\name(identifier)` for the written spelling without resolving the
identifier's value. `sys\priority(name)` queries the same operand properties
used for expression analysis. Separate `sys\operand` registration is removed.

In `@: ptr Struct`, `ptr` is a void pointer whose value refers to the Structure `Struct`. Prefix `@Struct` explicitly
obtains a numeric address. Machine-address operations retain the existing
memory/profile restrictions; no automatic address-taking is added to pass
methods or Structures.

Supported arithmetic precedence follows C; `=` is equality and `:=` is
assignment. `**` keeps the explicitly documented Python-like asymmetric
binding. Assignment remains low-priority and right-associative.

An operation obtains required values on demand, once per occurrence in a
particular evaluation. This does not change precedence or shorten an
assignment's RHS. `f(1 + v := 2 + 3)` obtains 5 from the assignment and passes
one actual 6; a standalone named actual is a different structural position.

Preserve short-circuiting and repeated loop-condition evaluation. A skipped
operand has no effects. A new iteration, call, or explicit eval is a new
evaluation; no permanent cache is written into the clean graph.

When emitting C, sequence effects to implement the LMX contract. Do not rely
on an unspecified C evaluation order to reproduce the chosen LMX order.

## 11. Import, copy, and merge

| Receiver | Argument role in every placement | Admitted sources |
| --- | --- | --- |
| `import` | CODE | One or more |
| `copy` | CODE | Exactly one |
| `merge` | CODE | Two or more |

All three receivers use the standard CODE argument algorithm in the translator
and interpreter, even when their records are written inside DATA. There is no
separate DATA-argument form or role-dependent source-processing branch.

Bare Structure references and anonymous Structure values are not calls:

~~~lmx
merge(A B)
merge((int: x 1) (int: y 2))
~~~

An explicit `Producer()` source is evaluated once when the receiver consumes it,
in ordinary order. This rule also applies to a receiver written in DATA; it does
not execute the record at P0 or replace it in the source graph.

Anonymous Structures can contain explicit calls and computed declarations. Apply
their normal contracts: the container is not itself an invocation, but grouping
is not a special quote that suppresses nested calls. Nor does it force every
initializer to execute eagerly.

Both copy and merge issue a field stream. Import issues eligible declarations
by reference. A standalone import contributes to the current namespace; a
nested import supplies its surrounding consumer without an additional hidden
import into the caller.

The import filter remains root const declarations as defined by ordinary DATA
reading. User Structure declarations are constant without explicit const.
A constant signature name created by `Name :: DATA` can qualify; the operand spelling `::` is not the imported declaration. Existing variable fields and separately nested descendants
do not become root imports.

Merge's first explicit source is its model. Overlay and slot preservation apply
only within that invocation. The receiving DATA context is never added as a
source or model. Separate operations supply separate streams, received under
ordinary declaration rules.

`f(copy(A))` supplies a stream. `f((copy(A)))` groups one structural result
before normal W/E. `struct := (copy(A))` assigns one structural result to an
admitting reference variable. Do not globally require or remove the extra group:
the consumer's intended material determines it.

Arity concerns admitted sources, not output fields. All three receivers retain
ordinary CODE-argument W/E in every placement, so a single written Structure may
supply several sources through E. The surrounding DATA context does not disable
that algorithm. The `::` signature operand and ordinary modifiers retain their own DATA-consuming contracts.

One source-to-copy map spans each copy/merge operation. Preserve sharing, cycles,
references and required lexical chains through that map. Do not copy every
emitted field independently. Keep the admitted native and independent-immutable
terminal exceptions. A stream consumer is not a new lexical parent.

Copying nodes is distinct from rewriting the source receiver record. All output
reception and semantic transformation remains in namespace. The graph retains
the written import/copy/merge Frames.

## 12. Memory, explicit editing, and native code

Read every graph record's type through its direct TypeRef: a reference to the
canonical immutable system Structure of the complete normalized LEFT. It is not
an int counter/index or a packed tag. The pointer prefix is immediately before
initialized payload: byteAddress(p)-sizeof(TypeRef), loaded once to obtain the
metadata address. Align both pointer and payload, padding before the prefix;
uninit contains only TypeRef. Dense elements and arbitrary native locals have
no individual record prefix. Ownership intervals never determine type.
[L2 physical ABI](L2_spec_en.md#value-record). A complete type description adds
no separate C layout per user model and creates no second executable graph.

Structures and reference Arrays share the descriptor and variable-size storage
contract. Use descriptor/index element references where required for movable
backing. A numeric Array is not an Array of pointers to tagged values.

Own local assignments do not publish to the source graph. A transparent caller
place changes the selected caller execution place, and an explicit graph
assignment replaces the fragment at its selected structural place. These are separate admitted destinations, not stages of a
load-dirty publication protocol.

Do not restore load-dirty, work-flush tables, copy-back, automatic executable-graph copies,
edit watchers, automatic native invalidation, or hidden compilation. Keep the
physical storage and ordinary copy/collection machinery that the current
contracts still require.

Implement the [zero-payload `uninit` rule](LMX_semantics.en.md#uninit-zero-payload):
`uninit:T` is its TypeRef only, with zero payload. No T cell or complete inner T
record is preallocated. `struct\novalue := 5` is impossible: the translator and the
interpreter reject a write into the clean graph into a record without a value place.
With `int: i -1` the write `struct\i := 0` stores the value. Assignment in the execution
frame remains independent of the clean source graph. P01 is closed; stable
Structure descriptors and descriptor/index Array-element references keep their
separate contracts.

Known native→native calls remain direct C calls. Hidden autofill values can be
ordinary parameters; transparent places carry the required cell address; the
retained fallback gives an own place. Native locals do not require artificial
arena record headers.

`sys\check` and `sys\checkL3` return diagnostics. `sys\translate` returns L1 and
errors. These operations do not run the application or `test`. `sys\compile`
performs clean-graph preparation, translation to L1/C, the required build/test phase, and then, only if the tests pass, machine
compilation and registration. Build tests run in interpretation mode on the graph being accepted through the ordinary
receiving contracts, after the clean graph and L1/C generation and before machine compilation; they may call
checkers/candidates but do not launch the graph's application entry or recursively
discover all nested DATA tests.

Keep admission stages distinct. Construction establishes known interface facts
without speculative user/default/test execution. Reached interpreter calls use
standard `satisfies`, with admission facts scoped to their operation or reception. Reuse an established match within that scope. For `dynamic: x`, emit the outstanding type check before the native L3 operation. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper and uses the value's actual tag. Explicit `satisfies` is executed in either
path. Required checks at an actual reception and actual-value conversion checks
remain in force, without a blanket rerun after every write.

`sys\endturn` reaches the normal turn boundary through finally blocks, without
ordinary catch interception or returning to the call site; it does not compile,
check, or publish an edit itself.

Keep explicit helper operations in `sys`. `parent` and `length` retain their
ordinary public contracts. `sys\indexof` uses the common immediate-element
access for Structure/Array<@>; do not add a permanent reverse-index table just
to answer it.

## 13. Integration and focused acceptance

Use dependency-closed changes. Establish the physical/address contract needed
by the semantic change, implement the shared worker, and align interpretation
and translation before treating individual examples as proof of the whole
feature. Avoid a temporary compatibility behavior becoming an undocumented norm.

Migration of legacy source forms is semantic:

- An old separate DATA argument is not mechanically renamed to args.
- An executable fn/sub definition becomes an ordinary Structure arrangement;
  a signature requirement becomes `Name :: DATA`.
- A merge with only one admitted source becomes copy; do not rewrite a single
  written `merge(S)` before W/E.
- A result intended as one Structure is explicitly grouped.
- Multiple DATA merges remain separate operations.
- Declaration actuals remain executable descriptions, not eager initializer values.
- Import retains its root-const filter and uses CODE arguments in every placement.
- Operator implementations adopt left/right and explicit properties.

A minimal acceptance set covers:

| Area | Observations |
| --- | --- |
| Parser | Written groups, blank-line/root closure, paired delimiters, preserved source forms |
| Selection | W/E ambiguity, named cursor, no speculative effects, no hidden-input selection |
| Binding | Own values, transparent cells, fallback copies, receiving dynamic opt-in and unmarked lexical controls, lifetimes |
| Declaration actuals | Retained DATA form without eager execution; positional supply even when the inner name matches an input; explicit outer named supply; ordinary admission; repeated step; body sees the receiving item and live source-context total |
| Signatures | Positional types, public signature names, candidate names/defaults, whole-tree templates |
| Streams | Input count versus output count, grouping, empty output, no destination model |
| Graph copying | Aliases, cycles, parents, per-operation maps, admitted retained branches |
| Expressions | Prepared/raw modes, short-circuiting, demand order, repeated eval, numeric result type |
| Native/walker | Value, type, selected address and write destination across the applicable four combinations |
| Thread/mail | One transport, ownership attachment, publication boundary, supervision distinct from lexical parent |

Reuse the detailed acceptance tables of the primary documents: the observations of
[binding](LMX_semantics.en.md#binding-observations), [callables](LMX_semantics.en.md#callable-observations), [operands](LMX_semantics.en.md#operand-observations),
[declaration arguments](LMX_semantics.en.md#declaration-observations), [field streams](LMX_semantics.en.md#field-stream-observations),
[Thread/Message](LMX_semantics.en.md#thread-message-observations) and [blank-line closure](LMX_grammar.en.md#levels). Record expected refusal, actual source inputs, reached values,
effect counts, diagnostics, and relevant addresses; a zero process exit is not
a substitute for those observations.

Use focused component checks for an isolated change. A full self-build or a full
suite has its own stage-boundary, ABI, format, or dependency justification; it is
not automatically required for every documentation edit or commit.

The maintained self-hosting kernel and its tests/build helpers are L2/L3 sources;
generated L1/C and the external C compiler/linker remain implementation artifacts
and host tools. Migration preserves assertions and actual native/walker
observations rather than wrapping an old helper in a new launcher.

For a genuine self-build acceptance, record two actual replacements G0→G1→G2,
the exact sources, toolchain and resulting artifacts. Do not infer it from one
successful translation or a binary comparison.

For this documentation packet, acceptance consists of integrated normative text,
consistent examples, current accepted supplements, and working archive-relative
links. It neither requires a repository render pipeline nor reports a runtime
gate as passed.

## 14. Handoff

Describe the concrete changes, their governing requirements, and the evidence
actually obtained. Keep implementation observations separate from intended
semantics. Do not alter an expected result solely to make a changed implementation
green.

The English packet is the current review edition. The accidentally supplied
Russian grammar is excluded at the author's request; a complete Russian edition
can follow after the English review. The author's requirements and supplements
are carried into the documentation in full; the documentation alone is the norm.

<a id="unified-20261122"></a>
## Current type and sequence rules

Use []T, [extentExpression]T and @T prefix forms. In TYPE, each [] or [size]
contributes one axis; VALUE/PLACE brackets remain indexing. Keep a declaration
colon distinct from atomic := and preserve indexed callable receiver heads.
Common P0 parses full size expressions; TYPE obtains each occurrence once in
lexical order and checks a nonnegative integer. `[](R)T` counts unspecified axes;
[R]T constrains one axis. No initializer still means uninit without allocation.

The normalized complete LEFT alone determines TypeRef. Equal requirements reuse
one immutable descriptor: [][]int equals `[](2)int`, []int lengths 2/3 share TYPE,
and [2][3]int differs from [3][2]int. Runtime [N]int reuses the canonical address
when its evaluated requirement matches. Names, initializer rows, actual length
and reserve never specialize type. Type producers, typeof and signature producers
return references; types returns references to descriptions, not int codes.

[][3]int and six flat elements determine [2,3]. [][]int with six elements is also
valid but retains two unknown extents, even when explicit rows validated [2,3]
during construction. A single missing size can be derived from length divided
by a positive known product when exact; several unknown sizes stay unknown.
[0][]int: [] and [][0]int: [] are valid incomplete zero shapes; [2][0]int: []
is fully specified. Reject proven contradictions, irregular explicit rows,
negative/noninteger sizes and impossible products. Lack of dimension information
fails only when a reached operation needs it. Never retain hidden per-value shape
or reconstruct runtime dimensions from discarded initializer rows.

The primary Lmx is always parent/length/storage. Capacity=length means NO secondary
descriptor, including empty/nD values. Capacity>length has only a compact capacity
entry in the existing optional association. sys\capacity checks that entry or uses
length. Reserve/resize preserve TypeRef, element stride and all fixed constraints;
length-dependent proofs/backing pointers still require valid guards after mutation.
No capacity-specific TYPE, extra Lmx field or hidden shape storage is allowed.

Compatibility is directed admission between complete descriptions, not pointer
equality. Receiving an existing ready object through another type does not retag
or copy it. Generic consumers admit compatible types; they cannot demand equality
with bare []T when a fixed-size [5]T also satisfies the intended contract.
Copy preserves normalized TYPE; restore interns the full description in the
destination and relocates TypeRefs. Reserve may become length without changing
type. Same-context attach preserves addresses and keeps metadata alive for every
live record, saved TYPE or native binding after donor release. Type descriptions
have finite bootstrapped meta-descriptions with ordinary graph cycles if needed.

sys\typeof(obj) already yields the canonical system Structure reference.
sys\descriptor(TypeRef) returns that SAME immutable Structure. This more specific
canonical TYPE contract takes precedence; user field layouts/names do not choose
it. Ordinary Structure/Array arguments retain the three primary-field addresses;
the no-argument current-DATA contract is unchanged. There is no integer lookup or
arbitrary-int pointer cast. Expose only facts of the complete LEFT and common
storage/compatibility rules; instance capacity remains sys\capacity(obj).
[TYPE descriptor](ARRAY_STORAGE.en.md#type-descriptor),
[complete representation](ARRAY_STORAGE.en.md#array-profiles),
[sized forms and derivation](ARRAY_STORAGE.en.md#sized-postfix).

**Migration gate:** [TypeRef migration checklist](../../projects/kernel-runtime.md#type-layout)
identifies unchanged prior-ABI LMX reflection/type-return sources, int-record
normalizer bridges and the teaching C runtime. Their []int type sequences,
return:int type queries, p-4 reads and four-byte tag assertions require source
migration and regeneration before runtime acceptance. No old native binary or
fixture receipt validates this ABI. Native entries/loaders must use matching
TypeRef width/alignment and relocate type addresses rather than serialize them.
This documentation-only addition is **DOC_SPEC_ADDITION_ONLY**, production
parser/translator/runtime acceptance **NOT_RUN**.

Use an explicit square initializer for an anonymous typed array, preserve arbitrary
pointer depth and distinguish []: pending from []@: pending. Universal sequences
inspect actual dense/reference storage; they do not cast dense T to void**.
Keep callback defaults and omitted actuals intact. Only the documented one-level
right-container opening is permitted; no P0 unwrap or private array/regex parser.
Use Message for concurrency. Runtime graph editing remains independent of optional
native compilation. [Normative details](CORE_SEQUENCES_REGEX.en.md).
