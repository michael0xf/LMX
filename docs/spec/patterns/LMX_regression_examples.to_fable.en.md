# LMX: renewed examples and regression cases for Fable

**Revision of 13 December 2026.** The cases cover per-call formal places, typed graph paths, source operations, operator use and the original acceptance scenarios.

**Verification status:** the examples have been reviewed against the attached documents and their stated arithmetic/state transitions checked. They have **not** been executed on an LMX kernel. These are acceptance inputs and expected results, not passing implementation receipts.

## Contents and coverage

| Section | Case families | Main observations |
|---|---:|---|
| [Binding, declarations, and import](#binding) | 18 | Defaults, receiver `context`, alias/copy distinction, signature labels, repeated declaration arguments |
| [Typing](#typing) | 7 | Physical field maps, used fields, callable contracts, behavior, nil and conversions |
| [Operands and evaluation](#operands) | 18 | Prepared/raw modes, effect counts, argument boundaries, precedence, source graph |
| [Validation and integration](#validation) | 5 | String checker, mock, catch, command/feedback, separate admission/test phases |
| [All 23 patterns](#patterns) | 23 | Complete independent source programs and distinguishing observations |
| [Graph, arrays, and persistence](#graph) | 13 | Local/source separation, copies, cycles, schema composition, references, returned method, zero-payload uninit |
| [Native and interpreter execution](#native) | 6 | Four path combinations, compilation/turn boundary, dispatch, cleanup |
| [Messages](#messages) | 4 | Serial ownership, fan-out, timeout arguments, storage transfer |
| [Phase contract Q01](#author-question) | — | Current construction, build-test, runtime and dispatch boundaries |

There are **94 case families**. Most contain several positive, negative, or repeated-call variants;
the table does not claim 94 executed tests. V05 uses the current separated-phase contract.
C-01 derives the no-RHS inline-local result from lexical-by-default declarations and shadowing: a distinct uninitialized place, not implicit copying of the outer local.

## 1. Authority, scope, and how to use this document

This corpus updates the earlier discussions of `add5`, defaults and free inputs, explicit DATA-contained actions, code/data roles, lexical copying, native reuse, local state, structural typing, `test`, `catch`, RegEx-like validation, mocks, and integration self-testing. It also supplies a new complete scenario for each of the 23 attached design patterns and focused cases for the integrated change requirements.

### Governing sources

The normative model is the supplied `docs/` packet. P23 follows the same operator rules as OP01. Pattern guides are companion examples of that model; a stale example does not establish a competing rule. The stream requirement fixes `import`, `copy` and `merge` as ordinary CODE-argument consumers in every placement.

| Code used below | Document / package path | Role |
|---|---|---|
| O / OPERAND | [LMX_semantics.en.md#operand-receiver](../LMX_semantics.en.md#operand-receiver) | Structural operand discovery, prepared/raw inputs, priorities, assignments, `sys\eval`, names |
| B / BIND | [LMX_semantics.en.md#binding-places](../LMX_semantics.en.md#binding-places) | Binding places, receiver-side `context`, actual parent, ordinary call, named `Name :: DATA` requirements |
| M / STREAM | [LMX_semantics.en.md#composition](../LMX_semantics.en.md#composition) | Ordinary CODE sources in every placement; streams, explicit grouping, one-source copy and multi-source merge |
| BLANK | [LMX_grammar.en.md#levels](../LMX_grammar.en.md#levels) | Blank-line block completion by the common parser |
| D / DECL | [LMX_semantics.en.md#declaration-arguments](../LMX_semantics.en.md#declaration-arguments) | Declaration arguments and their repeated execution; const-root import; signature-label mapping |
| UNINIT | [LMX_semantics.en.md#uninit-zero-payload](../LMX_semantics.en.md#uninit-zero-payload) | Code-only `uninit:T`, zero value payload, local writes versus explicit graph-fragment replacement |
| P1 / DP1 | [LMX_Design_Patterns.en.md](LMX_Design_Patterns.en.md) | Current examples 1–9 and explanatory corrections |
| P2 / DP2 | [LMX_Design_Patterns10-18.en.md](LMX_Design_Patterns10-18.en.md) | Current examples 10–18 |
| P3 / DP3 | [LMX_Design_Patterns19-23.en.md](LMX_Design_Patterns19-23.en.md) | Current examples 19–23, updated 21 November |
| S / SEM | [LMX_semantics.en.md](../LMX_semantics.en.md) | Current normative semantics with the supplied requirements integrated |
| G / GRAMMAR | [LMX_grammar.en.md](../LMX_grammar.en.md) | Current common parsing and lexical rules |
| [GUIDE] | [LMX_semantics_guide.en.md](../LMX_semantics_guide.en.md) | Worked explanations; superseded examples do not override the directives |
| L2 | [L2_spec_en.md](../L2_spec_en.md) | Runtime/representation contracts and machine-level boundaries |
| [CORE] | [CORE.md](../CORE.md) | Architecture; historical implementation descriptions remain historical |
| [CODING] | [L2_L3_CODING_INSTRUCTION.md](../L2_L3_CODING_INSTRUCTION.md) | Existing implementation, validation, and source-style workflow |
| README | [README.md](README.md) | Pattern inventory and verification scope |

Document links are relative to this file. Pattern comparisons, pattern guides and README are beside it; the normative documents are under `docs/`; the author's requirements and the accepted supplements are carried into them in full. Section names and anchors identify the current contracts. Obsolete exported-file line numbers have been removed. The final snapshot records the exact normative files bundled with this revision.

### Required handling of contradictions

**Infer the behavior from the current requirements and their general rules, then repair inconsistent explanations and examples. Ask the author only if the governing current requirements explicitly prescribe incompatible outcomes.** In that case, present both passages and the smallest distinguishing example, and continue independent corrections. Missing wording in an old example is not by itself a new language decision; neither the existing implementation nor an old passing test overrides the current rules.

An explicitly superseded statement is different: apply the accepted replacement and repair the stale documentation. Do not ask the author again whether to remove `sys\operand`, preserve the actual callable parent, or publish locals through `dirty`: the current directives already answer those questions. Q01 at the end records the now-separated admission/test phases. C-01 is resolved by lexical-by-default declarations and nested own-place shadowing; it no longer waits for a separate author decision.

### Running the examples

- Each full source listing is an independent fixture. Do not concatenate the entire document into one program; many fixtures deliberately reuse small names.
- Invoke the stated method from the existing test runner. Source-root loading and an R0 boot protocol are not invented here. A table of call variants uses the source fixture named immediately above it.
- Preserve physical blank lines. Under the current design-pattern documents a blank line closes the whole ordinary root block. There is no blank line inside a root that is intended to continue. `---` is used only where a genuine multi-level closure is needed.
- Start with a fresh graph unless a case explicitly specifies a sequence. A second run within one case is intentional where it tests state retention or reinitialization.
- A **source case** provides language code; a **graph/backend/protocol fixture** specifies construction and observations for the existing L2/L3 harness where public setup syntax is not fully specified. These descriptions are not new language APIs. Short expression blocks are probes or substitutions, not complete modules.
- Run negative variants separately. Record where rejection occurs when the governing text specifies a phase; otherwise assert the required refusal without inventing a diagnostic spelling. A successful translation alone does not establish a positive runtime result.
- Observe the numeric result, call counts, selected write destinations, source-graph preservation, and reference relationships relevant to the case. A matching final number can conceal wrong binding or an extra effect.
- Use the existing **L2/L3** test/harness path from [CODING]. This handoff introduces no maintained Python/C test runner and no blanket full-self-build requirement. Run the affected component and dependent cases first; use the existing broader gates when their conditions apply.

### Current decisions the examples intentionally encode

An executable Structure uses its actual parent as data. A call does not substitute another data graph. `Name :: Data` creates a positional signature requirement, not an executable function. Named actuals through that requirement use its public labels and then map by position to the real candidate.

Only a receiving `context` declaration enables caller namespace precedence over the callee's lexical source. Unmarked receiving names use their ordinary own/lexical context. Reading and autofill need no modifier on the caller source. A dynamic write to the selected caller place additionally requires `context` on that source field and all ordinary lexical write/admission constraints. Explicit paths/references keep their usual access rules; own places remain own, without copy-back. Typed and computed-type `context` declarations are full declarations: in actual DATA they are formals; in CODE they create own locals. An own input or local receives explicit/default/permitted autofill data in its own place. An external reference to a visible `context` declaration above the actual DATA can select an immediate caller place; retained transitive fallback remains an own value. B-03–B-05 deliberately distinguish those write destinations. The pattern cases distinguish explicitly passed references, free lexical names and graph state. [The common binding rule](../LMX_semantics.en.md#context-lexical-overlay)

For executable `C`, `D = parent(C)` describes its inputs. Each invocation gets its own formal places, including sibling and recursive calls sharing that header. Explicit actuals fill the current call's places. An omitted input may receive a value from an active lexical frame. Writing that own input never rewrites the suspended call's formal. A free lexical name can select an active outer owner's place directly. A path such as `node\int\value` selects a graph field. Calls can also share the target of an explicit reference.

Executing CODE contains no lexical function declarations, so an unmarked
CODE local cannot be a callee's hidden lexical environment. A returned CODE
reference does not keep a completed activation alive; G12 stores explicit
graph state, while `partial` stores its explicit captured values. Raw graph
`\`/`[]` access still follows ordinary Structure/Array rules and does not expose
an activation's local bindings. See the [per-call and lexical binding rules](../LMX_semantics.en.md#retained-data-frame)
and the separate [DATA-frame fixture](../examples/data_frames/README.md).
That additional fixture is not included in the 94 families counted above.

A source primitive without a value is a code-only `uninit:T` record with `sizeof(value) = 0`: it does not contain preallocated T storage or a complete inner T record. An ordinary local assignment changes the active place only. A write into the clean graph into such a record is impossible: it has no value place, and the translator and the interpreter reject it (the author's clarification of 2026-11-30). G13 checks these distinctions without imposing an allocation strategy.

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; duplicate same-level variable declarations are rejected. [Storage and assignment](../ARRAY_STORAGE.en.md).

An ordinary structural template retains all its fields. The consumer determines which nested fields require checking. A named `Name :: DATA` requirement instead compares the ordered input types and result contract. Behavior is checked by ordinary checker code. The direct checker programs and the phase-specific cases in Q01 exercise separate parts of the documented admission process.

### Earlier discussion → current regression case

| Earlier question or example | Cases |
|---|---|
| `add5(1, y := 25)` versus a genuine saved lexical value | B-01, B-02, G12 |
| DATA-contained action changing `y`; own copy versus dynamic caller-place access | B-03–B-05, P07, P10 |
| `int: i := findValue()` and organized code/data editing | B-07–B-08, G01–G02, G11 |
| `uninit:T`, zero payload, `nil` versus zero, no graph write into an uninitialized record | G13, B-06, C-01, T05 |
| Local variables and the former `dirty` discussion | B-03–B-08, G01–G02, N01, N06 |
| Dynamic binding after copying; explicit `node\` | B-02, G12, P22 |
| Copying, aliases, cycles, immutable sharing and prototype changes | G03–G06, P03, P12, P15–P17, P19–P22 |
| Native execution, interpretation, reuse and modified code | N01–N05, OP18 |
| Complete inspectable graph and serialization | OP17, G01, G10–G11 |
| Arrays as Structures; mutable backing and references | G07–G09, OP02, OP16 |
| Typing, `satisfies`, callable contracts and value guarantees | T01–T07, B-10–B-13, V01–V04 |
| RegEx analogue | V01 |
| Where a mock goes; actual candidate validation | V02, T02 |
| Nearby `catch`, cleanup and recoverable failures | V03, P01, P09, N06 |
| Interpreted integration stand / activation self-test | V04–V05, Q01 |
| Concurrency, Message ownership and remote calls | M01–M04 |
| The new operator and declaration-argument rules | OP01–OP18, D-01–D-04, P01, P23 |
| All 23 supplied design patterns | P01–P23: complete independent programs |

<a id="binding"></a>
## B. Binding, defaults, signatures, declaration arguments, and import

B-01–B-13 cover binding/callables, D-01–D-04 cover declaration arguments and import, and C-01 checks the derived uninitialized state of a new no-RHS local in an inline nested scope.

### B-01 — `add5`: compose a real default, retain the explicit argument

```lmx
Addition:
    int:
        x
        y
    return: int
    add:
        return: x + y

Checks:
    return: int
    demo:
        int: y := 100
        @: fiveContext := (merge(@Addition, (int: y := 5))), add5 := @fiveContext\add
        int:
            omitted := add5(1)
            overridden := add5(1, y := 25)
            zero := add5(1, y := 0)
        return: omitted * 10000 + overridden * 100 + zero
```
Run `Checks\demo()`. Expect **62601**, encoding `6`, `26`, `1`. The copied data still declares both `x` and `y`; explicit `y := 25` remains admissible. The caller's `y = 100` cannot replace the ready default 5. Zero is explicitly supplied, not omitted. The original `Addition\int\y` remains uninitialized; changing the copied default must not initialize it.

This replaces the historical ambiguous `merge(add; y: 5)` illustration: here the source explicitly composes the data containing the formal, and then selects its nested implementation. It does not compose a body and silently invent an input.

**Basis:** [own places and autofill](../LMX_semantics.en.md#binding-autofill); [parent and composition](../LMX_semantics.en.md#structural-call); [S] §20 (model slots and callable parts). Optional formal positions remain part of a signature: [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies).

### B-02 — External dynamic input and explicit lexical input after `merge`

```lmx
Source:
    context: int: y := 5
    methods:
        int: x
        return: int
        contextual:
            return: x + y
        lexical:
            @: owner := parent()
            return: x + owner\context\int\y

Checks:
    return: int
    demo:
        @: copied := (merge(@Source, ()))
        Source\context\int\y := 8
        int:
            y := 25
            a := copied\methods\contextual(1)
            b := copied\methods\lexical(1)
        return: a * 100 + b
```
With a fresh source, `Checks\demo()` returns **2606**. The `context` declaration belongs to `Source`, above the actual DATA `methods`, so contextual's external `y` selects the ordinary caller-local 25. The lexical method obtains the owner of its actual DATA with `parent()` and explicitly reads the copy's `owner\context\int\y = 5`. Afterwards the source field is 8 and the copied field remains 5. The `context` modifier remains in the graph path.

Reject `copied\methods\contextual(1, y := 25)` as an explicit call with an unknown formal: methods declares only `x`. Placing the full declaration `context: int: y` in methods would add an ordinary computed-type formal; placing it in CODE would create an own computed-type local. The current external declaration does neither. No unmarked computed-type declaration alternative is introduced.

**Basis:** [actual parent and composition](../LMX_semantics.en.md#structural-call); [external `context` declarations](../LMX_semantics.en.md#binding-caller-place); [receiver `context`](../LMX_semantics.en.md#context-binding); [fallback and explicit paths](../LMX_semantics.en.md#binding-fallback).

### B-03 — DATA-contained actions with own-copy and dynamic caller-place bindings

```lmx
Own:
    context: int: y
    step:
        y += 3

Free:
    context: int: y
    Action:
        step:
            y += 3

Checks:
    return: int
    own_copy:
        int: y := 0
        Own\step()
        return: y
    caller_place:
        context: int: y := 0
        Free\Action\step()
        return: y
```
| Call | Expected result | Actual write destination |
|---|---:|---|
| `Checks\own_copy()` | 0 | Own working place of `Own\step`, initially autofilled with 0 |
| `Checks\caller_place()` | 3 | The caller's existing local `y` |

`Own.y` is a `context` formal in the actual DATA of `step`, so autofill creates an own place. `Free.y` is a visible `context` declaration above `Action`, the actual DATA of the other `step`; that reference is external and may select the caller's place. The own-copy caller uses ordinary unmarked `int: y`; only a read supplies the new own value. The caller-place case declares its source `context: int: y := 0` to permit the callee to write that selected caller cell, subject to the ordinary lexical write constraints. A new `context` declaration inside either method body would instead create an own local and would not preserve the external alias. These actions are declared in DATA; the caller-local y is reached through explicit `context` permission, not lexical capture by a function nested inside CODE.

Variant: pass `Own\step(y := 10)` from caller `y = 0`; caller remains 0. This tests ordinary explicit copy semantics separately from autofill.

**Negative write control:** remove only `context` from the caller-place source. Lookup/read remains allowed, but `y += 3` must be refused without changing the caller. It must not silently write a fallback copy or copy a value back.

**Basis:** [binding places](../LMX_semantics.en.md#binding-places) and the [observations B01–B05](../LMX_semantics.en.md#binding-observations); [P1] §7.

### B-04 — A transit-only intermediary and an intermediary that establishes a place

```lmx
Actions:
    context: int: value
    Methods:
        change:
            value += 3
        transit:
            change()
        connected:
            int: observed := value
            change()

Checks:
    return: int
    through_fallback:
        int: value := 5
        Actions\Methods\transit()
        return: value
    through_place:
        context: int: value := 5
        Actions\Methods\connected()
        return: value
```
Expect **5** from `through_fallback()` and **8** from `through_place()`. `value` is declared with `context` in the lexical ancestor `Actions`, above the methods' actual DATA. `transit` never consumes it, so the retained older transitive channel gives `change` an own local copy. `int: observed := value` in `connected` consumes the visible external place; its following call forwards the established alias. The selected source in through_place is dynamic, so the subsequent write to that original caller cell is allowed under the ordinary lexical access rules. through_fallback only supplies a read to a retained own value and therefore keeps its source unmarked. The ordinary read does not redeclare the external `value`.

The harness must also inspect write identity in both cases, not merely allow these two numbers to arise from delayed copy-out.

**Basis:** [chain of calls](../LMX_semantics.en.md#binding-chain); the [observations B19–B21](../LMX_semantics.en.md#binding-observations). The ordinary read consumes the external dynamic name; the separate `observed` local does not replace its binding.

### B-05 — Retarget a caller-local reference without exposing a pointer-to-pointer type

```lmx
First:
    int: marker := 4

Second:
    int: marker := 9

Actions:
    context: @: selected
    Methods:
        replace:
            selected := @Second

Checks:
    return: int
    demo:
        context: @: selected := @First
        Actions\Methods\replace()
        return: selected\int\marker
```
Expect **9**. The `context` declaration is in `Actions`, above the actual DATA `Methods`, so `replace` uses an external place. The caller also marks the selected source field with `context`, authorizing this dynamic write under ordinary lexical write/admission rules. `selected` remains an ordinary reference variable in LMX; the hidden native address must address that variable's cell, not merely the previously selected Structure. `First\int\marker` remains 4. A second fixture giving `replace` an own declared `selected` input must leave the caller pointing at `First`.

**Negative write control:** with plain `@: selected := @First` in the caller, dynamic lookup may read the reference but the retargeting write is refused; the caller still refers to First. An explicit argument that fills an own formal and an explicit reference/path keep their ordinary ownership/access contracts.

**Basis:** [own place and caller's place](../LMX_semantics.en.md#binding-places); [the transparent caller place](../LMX_semantics.en.md#binding-caller-place); the [observation B06](../LMX_semantics.en.md#binding-observations).

### B-06 — The receiver opts into reading; the caller remains unmarked

```lmx
Sink:
    int: x
    return: int
    has_value:
        return: x != nil

DynamicSink:
    context: int: x
    return: int
    has_value:
        return: x != nil

Checks:
    return: int
    lexical_receiver:
        int: x := 7
        return: Sink\has_value()
    dynamic_receiver:
        int: x := 7
        return: DynamicSink\has_value()
    explicit_lexical_receiver:
        int: x := 7
        return: Sink\has_value(x := x)
    explicit_dynamic_receiver:
        int: x := 7
        return: DynamicSink\has_value(x := x)
```
Expect **0, 1, 1, 1**, respectively. No other `x` source is present in each isolated fixture. Only the receiving declaration enables implicit caller filling; every caller declares an ordinary `int: x := 7`. Both receivers accept explicit actuals. This case only reads/fills values; it grants no dynamic write to the unmarked caller cell. The comparisons use the existing uninitialized-value `nil` rule; an uninitialized integer is not zero.

`DynamicSink` has one formal, `context: int: x`. Moving the same declaration into CODE makes it a local. For a computed requirement, first declare `lmx: T`, then write `context: T: x`.

**Basis:** [receiver `context`](../LMX_semantics.en.md#context-binding); [autofill](../LMX_semantics.en.md#binding-autofill); [ordinary places](../LMX_semantics.en.md#binding-places).

### B-07 — A computed local is not overwritten code

```lmx
Producer:
    int: calls := 0
    return: int
    make:
        node\int\calls += 1
        return: 9

LocalCode:
    return: int
    demo:
        int: i := Producer\make()
        i := 12
        return: i
```
Starting with `Producer\int\calls = 0`, run `LocalCode\demo()` twice. Both calls return **12** and the persistent counter becomes **2**. The source declaration in `LocalCode\demo` continues to contain the call `Producer\make()`. Neither call publishes 12 into the source code or replaces the initializer. The second call must therefore still execute `make` once.

Compare the written code occurrences, initializer expression and their reference identities before and after the two runs using the existing graph inspector. Do not recursively equate all external pointee state: the explicitly mutated `Producer\int\calls` is an expected change. If serialization traverses that external graph, compare the relevant syntax fragment rather than asserting equality of the whole serialization. No dirty flags, writeback phase, automatic initializer destruction, or extra source graph is required to explain the behavior.

This is the current analogue of the earlier `int: i := findValue()` concern. The new accepted semantics make it an activation-local computation; its assignment no longer edits the code occurrence.

**Basis:** [declaration levels](../LMX_semantics.en.md#shadowing-levels); [the call frame](../LMX_semantics.en.md#call-frame-20261115); [binding in the executors](../LMX_semantics.en.md#binding-executors); [the graph and the nested levels of a passed form](../LMX_semantics.en.md#declaration-arguments).

### B-08 — Unused and explicitly replaced computed defaults remain unevaluated

```lmx
Producer:
    int: calls := 0
    return: int
    make:
        node\int\calls += 1
        return: 9

Deferred:
    int: value := Producer\make()
    return: int
    ignore:
        return: 4
    twice:
        return: value + value
```
Run these as independent cases from counter 0:

| Call | Result | `Producer\int\calls` afterwards |
|---|---:|---:|
| `Deferred\ignore()` | 4 | 0 |
| `Deferred\twice(value := 6)` | 12 | 0 |
| `Deferred\twice()` | 18 | 1 |

No entry pass executes every initializer. Two reads of the established working value do not run its initializer twice. A new independent call of `twice()` creates its ordinary new activation and runs the source initializer once again.

**Basis:** [autofill](../LMX_semantics.en.md#binding-autofill) and [initialization](../LMX_semantics.en.md#shadowing-levels); [the call frame](../LMX_semantics.en.md#call-frame-20261115); [the accepted form and the namespace](../LMX_semantics.en.md#declaration-arguments); [S] §12.

### B-09 — A callable's actual parent survives reference placement and import

```lmx
Original:
    int: value := 4
    return: int
    read:
        return: value

Other:
    int: value := 90
    @: alias := @Original\read
    return: int
    demo:
        return: alias()
```
Expect **4** from `Other\demo()`, even though the caller's data has a ready value 90. `Original\read` has its own ready input default 4 and its original parent. Storing its reference in `Other` does not reparent it. With the explicit call `alias(value := 90)`, expect 90 through ordinary actual supply, still without changing either graph value.

Also compare direct `Original\read()` with the unambiguous explicit dispatcher form `call(code := Original\read)`: same actual parent, same default, same result 4.

**Basis:** [structural call](../LMX_semantics.en.md#structural-call); [autofill](../LMX_semantics.en.md#binding-autofill); [import of a model, a named signature and an implementation](../LMX_semantics.en.md#import-model-signature).

### B-10 — Named-signature external labels map by position, even when candidate names are swapped

```lmx
PairSignature :: (int: left right; return: int)

Backend:
    int: right left
    return: int
    encode:
        return: right * 10 + left

Checks:
    return: int
    demo:
        @PairSignature: chosen := @Backend\encode
        return: chosen(left := 2, right := 7)
```
Expect **27**, not 72. The signature's `left` is external position 1, which maps to candidate `right`; signature `right` maps to candidate `left`. A direct `Backend\encode(left := 2, right := 7)` returns **72** because it uses the candidate's own labels.

This is deliberately a noncommutative operation; addition would conceal the incorrect name-based remapping.

**Basis:** [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies); [public labels](../LMX_semantics.en.md#fn-public-labels); [signature labels for passed declarations](../LMX_semantics.en.md#fn-public-labels).

### B-11 — A signature supplies type shape and public labels, not its default

```lmx
ValueSignature :: (int: publicValue := 1; return: int)

Backend:
    int: actualValue := 8
    return: int
    read:
        return: actualValue

Checks:
    return: int
    demo:
        @ValueSignature: chosen := @Backend\read
        int: a := chosen(), b := chosen(publicValue := 0)
        return: a * 10 + b
```
Expect **80**. The first call uses the candidate's default 8; the second explicitly supplies 0. The default 1 in the named signature description is not installed in the candidate. Reject `chosen(actualValue := 3)` as an unknown external label, while direct `Backend\read(actualValue := 3)` returns 3.

Variant with `required: context: int: actualValue`, with or without a default: signature compatibility can still be positive, but `chosen()` is inadmissible even if the caller has a local `actualValue`. The call's missing required actual is decided before autofill. Supplying `publicValue := 3` passes the positional actual explicitly.

**Basis:** [the named signature and its data](../LMX_semantics.en.md#fn-signature); [public labels](../LMX_semantics.en.md#fn-public-labels); [declaration selection and `required`](../LMX_semantics.en.md#declaration-selection); [signature labels for passed declarations](../LMX_semantics.en.md#fn-public-labels).

### B-12 — Type order matters; optional positions do not vanish

```lmx
SelectionSignature :: (int: count; []char: text; return: int)

Compatible:
    int: n
    []char: s
    return: int
    choose:
        return: n

Reordered:
    []char: text
    int: count
    return: int
    choose:
        return: count
```
- Accept `@SelectionSignature: selected := Compatible\choose`.
- `selected(text := "abc", count := 6)` returns 6.
- Reject `@SelectionSignature: selected := Reordered\choose`: the candidate type order is `Array<char>, int`.
- Direct `Reordered\choose(count := 6, text := "abc")` remains valid and returns 6.
- Reject candidates with one fewer declared input, including a missing optional input, or a different presence/type of result.

This is a compatibility test, not an assertion that two algorithms with the same signature return the same result.

**Basis:** [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies) and [public labels](../LMX_semantics.en.md#fn-public-labels).

### B-13 — A field stream and a whole Structure

```lmx
Arg:
    int: x := 9

Numeric:
    int: x
    return: int
    read:
        return: x

Structural:
    @: object
    return: int
    read:
        return: object\int\x
```

| Call | Expected observation |
|---|---|
| `Numeric\read(Arg\int\x)` | The selected integer is 9. |
| `Numeric\read(x := @Arg)` | Reject the structural pointer for an integer formal. |
| `Structural\read(object := @Arg)` | The whole structure supplies a compatible field. The result is 9. |
| `Structural\read(@Arg)` | The positional call receives the same pointer and returns 9. |

A consumer of `copy(@Arg\int)` receives the fields of the selected type branch. No second whole-versus-expanded candidate is tried. See [composition](../LMX_semantics.en.md#composition).

### D-01 — Repeated declaration arguments: negative, zero and positive elements

```lmx
cycles:
    @: iteration body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

stream:
    int: calls := 0
    return: int
    next:
        throws: Stop
        node\int\calls += 1
        if: node\int\calls = 1
            return: -2
        if: node\int\calls = 2
            return: 0
        if: node\int\calls = 3
            return: 4
        throw: Stop()
    demo:
        node\int\calls := 0
        int: total := 0
        cycles\iterate: int: item := stream\next()
            item += 3
            total += item
            total += item
        return: total
```
Run `stream\demo()`. Expect **22** and `stream\int\calls = 4`.

| Step | `next` result | Body's `item` after `+= 3` | Added to `total` |
|---|---:|---:|---:|
| 1 | −2 | 1 | 2 |
| 2 | 0 | 3 | 6 |
| 3 | 4 | 7 | 14 |
| 4 | `Stop` | No body execution | 0 |

The initializer runs once per executed step; two reads in the body do not run it again. Zero is a data value. The accepted declaration remains executable for the next step; the body sees the established receiving-activation place. Calling `demo()` again starts a fresh total and repeats the result; the definition of `cycles` gains no persistent `item` field.

Repeat after systematically renaming `iteration/body/item` to `advance/action/element`. The results must be unchanged; no name-specific special branch is permitted.

**Basis:** [passed declarations and their execution](../LMX_semantics.en.md#declaration-arguments) and the [canonical example](../LMX_semantics.en.md#declaration-arguments); [P1] §1 (the local accumulator and iterator arrangement).

### D-02 — Reorder named declaration arguments without reordering execution

Reuse D-01 and replace only its loop invocation with:

```lmx
cycles\iterate(
    body := (item += 3; total += item; total += item),
    iteration := int: item := stream\next()
)
```
Expect the same **22**, four `next()` calls and three body executions. Passing `body` first does not execute it first; `iterate` controls that order.

The following on-position named actual followed by a positional actual is also admissible:

```lmx
cycles\iterate(iteration := int: item := stream\next(), (item += 3; total += item; total += item))
```
Reject this off-position named actual followed by an unnamed actual:

```lmx
cycles\iterate(body := (), int: item := stream\next())
```
The rejection precedes initializer execution. With the valid empty-body variant below, expect four `next()` calls and no body effects; empty Structure is a supplied value:

```lmx
cycles\iterate(body := (), iteration := int: item := stream\next())
```
**Basis:** [positional counter](../LMX_semantics.en.md#named-actuals) and the [named record of the same call](../LMX_semantics.en.md#declaration-arguments).

### D-03 — A declaration is passed positionally as DATA; its internal name is not matched

```lmx
Producer:
    int: calls := 0
    return: int
    make:
        node\int\calls += 1
        return: 7

Receiver:
    @: first
    int: second
    return: int
    ignore:
        return: 4
    runFirst:
        first()
        return: 4
```
Run from counter 0 in separate fixtures:

| Call | Result | Producer calls | Meaning |
|---|---:|---:|---|
| `Receiver\ignore(int: second := Producer\make())` | 4 | 0 | The whole declaration goes to first position `first`; its internal name `second` is irrelevant to mapping |
| `Receiver\ignore(int: item := Producer\make())` | 4 | 0 | Renaming the declaration changes neither the selected position nor admission |
| `Receiver\runFirst(int: item := Producer\make())` | 4 | 1 | Explicit `first()` executes the accepted declaration later |
| `Receiver\ignore(first := int: item := Producer\make())` | 4 | 0 | The outer label explicitly selects `first`; the declaration remains DATA |
| `Receiver\ignore(second := int: item := Producer\make())` | Rejected | 0 | The outer label selects primitive `second`; a structural declaration is not replaced by its initializer result to make it fit |
| `Receiver\ignore(second := Producer\make())` | 4 | 1 | Ordinary callable actual executes under the ordinary call contract |

The first declaration fills position `first` as a complete DATA Structure even though an input named `second` exists. There is no inner-name lookup, same-name replacement branch, or retry at another position after a failed admission. Passing the form neither executes it nor overwrites `Receiver`'s source graph. An explicit later invocation and an ordinary callable actual retain their normal execution contracts. D-01's body also retains the live source `total`; the accepted declaration and body are not independent fallback copies.

**Basis:** [passing a declaration receiver](../LMX_semantics.en.md#declaration-arguments); [the boundary between a declaration receiver and a call](../LMX_semantics.en.md#declaration-arguments); [the call frame](../LMX_semantics.en.md#call-frame-20261115).

### D-04 — Import ordinary structure names and signature names, preserve parents

```lmx
Library:
    const: int: factor := 3
    int: mutableValue := 90
    Inputs:
        int: n
        return: int
    TransformSignature :: @Inputs
    Transform:
        int: n
        return: int
        apply:
            return: n * 3
    ---
    @TransformSignature: selected := @Transform\apply

Use:
    import: @Library
    return: int
    demo:
        @TransformSignature: chosen := @Transform\apply
        return: chosen(4) + factor
```
Expect **15**. `factor`, `Inputs`, `TransformSignature` and `Transform` become imported names. `mutableValue` and `selected` do not. Nested `n`, `return` and `apply` are not lifted into `Use`; the actual parent of the chosen callable remains `Library\Transform`. This is namespace import, not graph copying or parent replacement.

Negative fixtures directly reading bare `mutableValue` or `selected` in `Use\demo`, with no other source in scope, must fail at the ordinary reached name resolution. Do not claim a negative test from a dead branch.

Multi-source variant: supply another Structure containing `const: int: bias := 2`, replace the import with `import(@Library @Extra)`, and add `bias` to the final expression. Expect `17`, with the original imported parents preserved. Exercise the import both in `Use`'s DATA and as reached code in `demo`; its source arguments use ordinary CODE processing in both placements. The written import record stays in the source graph.

In a nested-consumer harness, `f(import(@Library @Extra))` supplies its stream to `f` only; it must not also install the imported names in the caller as an extra effect.

**Basis:** [import of a model, a named signature and an implementation](../LMX_semantics.en.md#import-model-signature); the [observations I01–I09](../LMX_semantics.en.md#declaration-observations); [import](../LMX_semantics.en.md#import-receiver); [streams and expression grouping](../LMX_semantics.en.md#composition).

### C-01 — A new local without any available source has the uninit type

This negative fixture has no available lexical or caller source named `missing`. It does not claim that an uninitialized source-graph declaration cancels an existing lexical frame binding. The positive counterpart is [ordinary frame-value binding](../examples/dynamic_binding/008_frame_value_binding.lm3).

```lmx
Worker:
    return: int
    work:
        int: x := 5
        if: x = 5
            int: missing seen := missing
        return: x
```

**Expected:** ordinary int admission rejects the distinct `uninit:int` at `int: seen := missing`; no integer payload is fabricated. **Positive control:** initialize only `missing` with 9; the call returns 5, and outer x is unchanged. `required` is not an initialization test and is unnecessary here.

<a id="typing"></a>
## T. Typing, explicit structural requirements, and behavior

These are current LMX analogues of the earlier typing discussion. They test explicit structural requirements, ordered callable requirements, initialization state, and concrete value validation.

<a id="t01--a-models-physical-field-order-need-not-match-the-candidates"></a>
### T01 — A model's physical field order need not match the candidate's

```lmx
CoordinateModel:
    int:
        x
        y

Scrambled:
    int:
        y := 7
        extra := 91
        x := 4

CoordinateProbe:
    return: int
    run:
        @CoordinateModel: view := @Scrambled
        int: before := view\int\x * 10 + view\int\y
        view\int\x := 9
        return: before * 100 + view\int\x * 10 + view\int\y
```
Run `CoordinateProbe\run()` from the written initial graph. Expect **4797**.
Afterward `Scrambled\int\x = 9`, `Scrambled\int\y = 7`, and `Scrambled\int\extra = 91`.
The typed reference transports the same candidate, without an implicit copy.

The harness must inspect the established correspondence: model `x` resolves to
the candidate's actual `x` place, despite its different physical position; model
`y` resolves to the candidate's `y`. Taking addresses and writing through the
correspondence must select those same places. Do not sort the source fields or
mistake the model's slot zero for the candidate's slot zero.

Run the public code in interpreted and native execution where supported. Test
the presence/absence of any automatic admission invocation separately under the
phase-specific cases in V05/Q01; this result oracle checks the admitted program's values and places.

**Basis:** [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies) (used field requirements, extra candidate fields
permitted); [S] §7 (physical correspondence); [L2] §14
(correspondence belongs to the reception/traversal, not a persistent arena map).

### T02 — Same positional signature, different behavior

```lmx
UnaryNumber :: (int: input; return: int)

Increment:
    int: value
    return: int
    apply:
        return: value + 1

Decrement:
    int: argument
    return: int
    apply:
        return: argument - 1

Checker:
    @: candidate
    return: int
    at_zero:
        return: candidate(0) = 1

BehaviorProbe:
    return: int
    run:
        @UnaryNumber: first := @Increment\apply, second := @Decrement\apply
        int:
            good := Checker\at_zero(candidate := first)
            bad := Checker\at_zero(candidate := second)
        return: good * 10 + bad
```
Run `BehaviorProbe\run()`. Expect **10**. Both reference initializations satisfy
the same positional callable requirement: one integer input and an integer result.
The methods have different formal names and different bodies. The ordinary
checker returns 1 for the first and 0 for the second.

This source calls the checker explicitly, so its expected behavior does not
depend on an implicit invocation of `test`. A single successful
test of `Increment` is a statement about the performed check; it is not a proof
about all possible inputs or a reason to accept the decrementing implementation.

**Basis:** [the named signature](../LMX_semantics.en.md#fn-signature), [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies) and [public labels](../LMX_semantics.en.md#fn-public-labels), especially; [S] §7
(ordinary checker candidate, integer verdict). This is the direct analogue of
distinguishing a type-correct function from a function with the required behavior.

### T03 — An explicit model checks used fields at every accessed nesting level

Use graph fixtures corresponding to these ordinary declarations:

```lmx
Minimal:
    int: x

Richer:
    int:
        x
        y

OnlyX:
    int: x := 12

Both:
    int:
        y := 5
        x := 12
        spare := 100
```
Invoke `satisfies` explicitly in the harness. `ConsumerReadingOnlyX` uses `x`; `ConsumerReadingXAndY` uses both `x` and `y`. Pass the Structures by address and distinguish success from the implementation's representation of its result:

| Direct check | Required outcome |
|---|---|
| `satisfies(@OnlyX, @Minimal, @ConsumerReadingOnlyX)` | Success |
| `satisfies(@OnlyX, @Richer, @ConsumerReadingXAndY)` | Failure: the used field `y` is missing |
| `satisfies(@Both, @Richer, @ConsumerReadingXAndY)` | Success: field order and unused `spare` do not affect the check |
| `satisfies(@OnlyX, @Richer, @ConsumerReadingOnlyX)` | Success: the used field `x` is present and compatible |

Used fields are checked at every nesting level explicitly accessed by Consumer. A named `Name :: DATA` requirement compares ordered input types and the result, as in T02.

**Scope:** [SEM] §7 applies this rule to explicit structural models at every nesting level accessed by Consumer. The graph retains both `x` and `y` in `Richer`; `ConsumerReadingOnlyX` checks `x`, while `ConsumerReadingXAndY` checks both fields.

No check above materializes a missing `y` or fills it from a default in the model.
Constructing a richer candidate is a separate explicit composition operation.

**Basis:** [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies); [the operand header requirement](../LMX_semantics.en.md#operand-receiver)
(checking does not insert missing fields).

### T04 — A consumer can use a small interface without inventing a larger model

```lmx
Point:
    int: x := 12

LargerPoint:
    int:
        unused := 99
        x := 27

XReader:
    @: object
    return: int
    read:
        return: object\int\x

UseProbe:
    return: int
    run:
        return: XReader\read(object := @Point) * 100 + XReader\read(object := @LargerPoint)
```
Run `UseProbe\run()`. Expect **1227**. `XReader` consumes `x`; both candidates provide a compatible `x` field. T03 applies the same rule when a model is supplied explicitly.

Negative fixture: supply a Structure with no `x`, reach the read, and require
ordinary refusal of the unsatisfied used access. Do not assign a default zero or
reinterpret an arbitrary physical slot as `x`. Keep admission timing and whether
a statically known failure is diagnosed before that execution in the separate
phase-specific tests.

**Basis:** [S] §§6–7 (structural genericity and used accesses) and [ordinary structural models](../LMX_semantics.en.md#fn-satisfies).

### T05 — Zero, an omitted input and an explicit nil are distinguishable

```lmx
Presence:
    context: int: value
    return: int
    is_set:
        return: value != nil
    require_value:
        required: value
        return: value

PresenceProbe:
    return: int
    missing:
        return: Presence\is_set()
    zero:
        return: Presence\is_set(value := 0)
    autofilled:
        int: value := 7
        return: Presence\is_set()
    explicit_nil:
        int: value := 7
        return: Presence\is_set(value := nil)
```
Run `missing` from a context with no other available `value` source. Expected
results are respectively **0, 1, 1, 0**. Explicitly supplied zero is initialized;
explicit nil is supplied and must not be replaced through omitted-input autofill.

`Presence\require_value(value := 0)` returns **0**. Calling `require_value()`
reaches `required: value` and refuses even if dynamic binding or a lexical source
has already initialized value: this call supplied no explicit actual. The
reached CODE check observes supply, not initialization. Explicit nil counts as
supply for `required`; returning it as int has its separate ordinary admission.
An uninitialized integer must not become an initialized zero merely because a
machine representation happens to contain zero bits.

**Basis:** [autofill](../LMX_semantics.en.md#binding-autofill); [S] §9; [S] §12; [L2] §2 (typed nil and comparison). No arithmetic on nil is asserted here.

### T06 — Representation compatibility is not actual-value range validation

**Kind:** explicit-converter fixture. Supply ordinary `u16` and `u8` descriptions
and the explicitly reachable converter prescribed by the chosen Message's
conversion context. Invoke that converter directly; do not guess a new source
spelling for its registration or rely on automatic `test` scheduling.

| Value received through the selected conversion | Expected |
|---|---|
| `u16(0)` to `u8` | `0` |
| `u16(255)` to `u8` | `255` |
| `u16(256)` to `u8` | Range refusal, never wrapping to `0` |

Instrument the converter. Pure interface checking invokes it **zero** times.
The explicit conversion invokes it once for the selected value. A positive
structural comparison cannot be used to skip the concrete `256` check. Where
the conversion is absent from the supplied context, report the missing route;
do not search a hidden process-wide chain.

For `1.5` to an integer, require an explicitly selected rounding policy before
assigning an expected numeric result. This corpus does not silently borrow a
numeric policy from ML, Ada, C or Python.

**Basis:** [S] §5; [S] §6; [S] §8 case 11.
The test concerns an explicit converter's behavior; it does not settle whether
the runtime automatically executes admission checks in other contexts.

### T07 — Type parameters belong to the current call

```lmx
Identity:
    lmx: T
    T: arg
    return: T
    identity:
        return: arg
```

Supply the `int` descriptor and an int in one call. In another call supply the `double` descriptor and a double. Each result must preserve that call's declared type. A nested call must leave the suspended call's `T` intact. For a second independent requirement declare `lmx: T2`.

See [computed declarations](../LMX_semantics.en.md#computed-type-head).
<a id="operands"></a>
## OP. Operands, expression evaluation, and argument boundaries

One DATA template covers prefix, suffix and infix use. The first input is an
`lmx` of any name. The field `operatorPriority` separates at most one left
input from at most one right input. The names and types of these inputs are
chosen by the author. A whole group or array occupies one position.

The grouper selects occurrences without executing them. It determines the
common operation type under the ordinary conversion rules and supplies its
descriptor first. The internal left count is then one and the external count
is zero. An explicit depth alone adds a final named argument `depth := val`.
Each consumer requests a value, place or source expression. `linear` changes
grouping order and retains these argument rules.

Each missing side receives `nil` on each application and remains unsupplied
for `required`. A written zero counts as supplied. The examples with
`required: left right` therefore require infix use. OP16 varies that contract.
These are expected observations pending execution on a kernel.

### OP01 — An ordinary method acquires operand use from its actual DATA

```lmx
numeric_ops:
    lmx: T
    T: left
    operatorPriority: "+"
    T: right
    required: left right
    return: int
    subtract:
        return: left - right

arithmetic:
    return: int
    precedence:
        import: numeric_ops
        return: 30 subtract 4 * 3
    association:
        import: numeric_ops
        return: 30 subtract 4 subtract 3
```
Expected:

| Entry | Result | Distinguishing requirement |
|---|---:|---|
| `arithmetic\precedence()` | 18 | Multiplication supplies `12` to `subtract`; a fabricated right-tail group must not swallow unrelated operations. |
| `arithmetic\association()` | 23 | Equal addition-level operations associate left to right. |

There is no registration call. `subtract`'s DATA is `numeric_ops`, including when
its name is imported into `arithmetic`.

Source: [operand discovery](../LMX_semantics.en.md#operand-receiver); [prepared values](../LMX_semantics.en.md#prepared-operands); [precedence](../LMX_semantics.en.md#assignment-inside-expression); P23.

### OP02 — One right argument may itself be a group

```lmx
several_ops:
    lmx: T
    @int: left
    operatorPriority: "+"
    @: right
    required: left right
    return: int
    weighted:
        @: digits := \right
        return: \left * 1000 + \digits[0] * 100 + \digits[1] * 10 + \digits[2]

several:
    return: int
    demo:
        import: several_ops
        return: 2 weighted (3 5 7)
```

`several\demo()` is expected to return **2357**. After the type descriptor,
`left` addresses `2` and `right` addresses the whole group `(3 5 7)`.
The `weighted` body chooses to inspect that group's members.
The spelling `2 weighted 3 5 7` does not give this operation three right inputs.

| Application | Left actual | Right actual |
| --- | --- | --- |
| `(a b) op (c d)` | One whole anonymous group | One whole anonymous group |
| `(a b) op ((c d))` | One whole anonymous group | The nested group as written; no sole-right flatten rule |
| `a op [c d]` | Scalar `a` | One typed Array |
| `prefixOp (c d)` | Missing (`nil` if declared) | One whole group |
| `(a b) suffixOp` | One whole group | Missing (`nil` if declared) |
| `a op @S` | Scalar `a` | One explicit pointer |
| `f(S)` where nonoperator `S` is an `lmx` link to `2 7` | Not an operator application | S retains the group `(2 7)`; the receiving DATA contract determines its consumption |
| `f(produce())` where the demanded result is such an `lmx` | Not an operator application | The result retains its group boundary without replaying `produce()` |
| `Name :: (int: a b; return: int)` | Declaration name | One DATA group |

Grouping does not execute an unselected branch to inspect a possible result.
Static material is grouped ahead of consumption; a demanded computed array
retains the same boundary once it becomes available. Every group is itself
LMX: a structure and an array. Nested single-atom groups can reduce to that
atom. With `S1: 3` and `S2: 5`, `1 + 2 + S1 S2 + 4` contains two Expressions
and produces the LMX group `(6 9)`. The consuming operation determines
whether its contents are values, places or unevaluated forms.

For `(a b c) := (a c b)`, assignment receives one left place group and one right
value group and performs the group operation itself. All selected source values
are read before the first write. This does not introduce a general right-tail
packing rule or a target-method search over alternative argument readings.

Source: [grouping](../EXPRESSION_GROUPING.md); [operand inputs](../OPERATOR_DEPTH.en.md).

### OP03 — Consumer demand reads one value or explicitly evaluates source twice

The two operations declare different consuming behavior. Typed value demand in
`prepared_ops` prepares one value; `raw_ops` explicitly evaluates the selected
source occurrence twice. No template mode flag controls this choice:

```lmx
meter:
    int: calls := 0
    return: int
    next:
        node\int\calls += 1
        return: node\int\calls

prepared_ops:
    lmx: T
    T: left
    operatorPriority: "+"
    T: right
    required: left right
    return: int
    twice:
        return: left + left

raw_ops:
    lmx: T
    @: left
    operatorPriority: "+"
    @: right
    required: left right
    return: int
    twice:
        int: first := sys\eval(left), second := sys\eval(left)
        return: first + second

evaluation:
    return: int
    prepared:
        import: prepared_ops
        return: (meter\next() twice 0)
    raw:
        import: raw_ops
        return: (meter\next() twice 0)
```
| Sequence, beginning with `meter\int\calls = 0` | Returned values | Final calls |
|---|---|---:|
| `evaluation\prepared()` twice | `2`, then `4` | 2 |
| `evaluation\raw()` twice, in a fresh fixture | `3`, then `7` | 4 |

The value consumer obtains one value per reached evaluation and reads it twice.
The raw consumer explicitly starts two evaluations of the same source occurrence.
Neither behavior installs a persistent result cache into the source graph; the
common grouper does not run either producer by itself.

Source: [prepared values](../LMX_semantics.en.md#prepared-operands); [original occurrences](../LMX_semantics.en.md#raw-operands) and [`sys\eval`](../LMX_semantics.en.md#expression-eval); [demand and once-only](../LMX_semantics.en.md#assignment-inside-expression).

### OP04 — A raw operand chooses which source occurrence to execute

```lmx
meter:
    int: calls := 0
    return: int
    next:
        node\int\calls += 1
        return: node\int\calls

selection_ops:
    lmx: T
    @: left
    operatorPriority: "+"
    @: right
    required: left right
    return: int
    select_value:
        @: alternatives := \right
        if: sys\eval(left)
            return: sys\eval(alternatives[0])
        return: sys\eval(alternatives[1])

selection:
    return: int
    first:
        import: selection_ops
        return: 1 select_value (19 meter\next())
    second:
        import: selection_ops
        return: 0 select_value (meter\next() 23)
```
`selection\first()` returns **19**; `selection\second()` returns **23**.
Both leave `meter\int\calls = 0`. The operator receives one right group.
Only its selected member is evaluated. A later walk over the other member
does not invoke it.

Source: [original occurrences](../LMX_semantics.en.md#raw-operands) and [`sys\eval`](../LMX_semantics.en.md#expression-eval); [short-circuiting](../LMX_semantics.en.md#assignment-inside-expression).

### OP05 — Forwarding a raw occurrence preserves its original context

```lmx
helpers:
    @: fragment
    int: n := 900
    return: int
    evaluate:
        return: sys\eval(fragment)

origin_ops:
    lmx: T
    @: left
    operatorPriority: "+"
    @: right
    required: left right
    return: int
    original:
        int: n := 700
        return: helpers\evaluate(fragment := right)

origin:
    int: n
    return: int
    read:
        import: origin_ops
        return: (0 original n)
```
`origin\read(6)` returns **6** and `origin\read(11)` returns **11**. Neither
the operator's `n = 700` nor the helper's `n = 900` captures the source name.
The source context must identify the particular live invocation, not just its
graph address.

Additional harness case: keep the raw reference after `origin\read` has returned.
Do not accept an implementation that silently resurrects the completed activation
or substitutes another invocation with the same code address. The directive gives
no lifetime extension; use the existing invalid-lifetime behavior rather than
inventing a new exception name in this corpus.

Source: [`sys\eval` and the source context](../LMX_semantics.en.md#expression-eval); [observations R05–R08, R13](../LMX_semantics.en.md#operand-observations).

### OP06 — An operand returning a reference still returns a reference

```lmx
reference_ops:
    lmx: T
    @int: left
    operatorPriority: "+"
    @int: right
    required: left right
    return: @
    keep_left:
        return: left

references:
    return: int
    demo:
        import: reference_ops
        @: selected := (17 keep_left 99)
        return: \selected
```
`references\demo()` returns **17**. Before the explicit dereference, `selected`
is a reference to the prepared left value. The operand application must not
automatically turn a `return: @` into an arbitrary logical value, nor add a second
reference layer absent from an ordinary call of the same method.

In a fresh fixture declare `int: x := 17` and `int: y := 99`. Call
`keep_left(type(x) @x @y)` directly after importing `reference_ops`.
Compare the result type and addressed value with the operator application.
Neither invocation supplies a depth.

Source: [prepared values](../LMX_semantics.en.md#prepared-operands); [references and storage](../LMX_semantics.en.md#operand-storage).

### OP07 — Ordinary callable references do not execute their targets

```lmx
actions:
    int: calls := 0
    return: int
    next:
        node\int\calls += 1
        return: node\int\calls
    demo:
        @: selected := @next
        int: before := node\int\calls, result := selected()
        return: before * 100 + result
```
With a fresh graph, `actions\demo()` returns **1** and `actions\int\calls` becomes
**1**. Capturing the reference performs no first call. An ordinary dereference
of a callable reference likewise does not execute its body.

Separate address-expression probe, with a graph Structure `S` supplied:

```lmx
(@S + 1) - @S
```
Expected numeric result: **1**, under the explicit numeric-address rule of this
directive. `@: p := @S` explicitly stores the ordinary pointer; a bare `S` is an `lmx` link. This probe does not
dereference the fabricated address `@S + 1`.

Source: [operand discovery](../LMX_semantics.en.md#operand-receiver); [reference and numeric address](../LMX_semantics.en.md#method-reference-assignment). The explicit numeric-address decision
overrides older contradictory text; it is not a request for implicit pointer
arithmetic on ordinary L3 references.

### OP08 — Embedded assignment changes the receiving activation's place

```lmx
sink:
    int: x scratch := 100
    return: int
    inspect:
        return: x * 100 + scratch

expressions:
    int: scratch := 77
    return: int
    ungrouped:
        int: result := sink\inspect(2 + scratch := 3 * 4)
        return: result * 100 + scratch
    grouped:
        int: result := sink\inspect(2 + (scratch := 3) * 4)
        return: result * 100 + scratch
```
| Entry | `sink.inspect` receives | Its `scratch` | Caller `scratch` | Result |
|---|---:|---:|---:|---:|
| `expressions\ungrouped()` | one actual, `x = 14` | 12 | 77 | 141277 |
| `expressions\grouped()` | one actual, `x = 14` | 3 | 77 | 140377 |

The same final value of the positional argument does not imply the same effects.
The embedded assignment neither adds a named actual nor writes the caller's
separate same-named place. Its receiver demands the result of this particular
assignment even though `scratch` previously had the ready value `100`.

Source: [embedded assignment and demand](../LMX_semantics.en.md#assignment-inside-expression); [the call frame](../LMX_semantics.en.md#call-frame-20261115).

### OP09 — A standalone named actual still obeys the positional cursor

Reusing the `sink` declaration from OP08:

| Call | Expected |
|---|---|
| `sink\inspect(x := 14, 12)` | Accepted; `x` is named at its current first position, then `scratch` receives `12`; result 1412. |
| `sink\inspect(scratch := 12, x := 14)` | Accepted; two named actuals; result 1412. |
| `sink\inspect(scratch := 12, 14)` | Rejected: a positional actual follows an out-of-position named actual. |
| `sink\inspect(2 + scratch := 3 * 4)` | Accepted; one positional actual, not the preceding rejected two-actual form. |

Put a visible producer call into the second actual of the rejected form. A shape
error available before effects must reject it before executing that producer.
For the two accepted named actuals, instrument their RHS and verify written-order
evaluation; mapping destinations must not reorder their effects.

Source: [Named signatures and structural templates](../LMX_semantics.en.md#fn-signature); [named and embedded assignment](../LMX_semantics.en.md#assignment-inside-expression); [declaration selection](../LMX_semantics.en.md#declaration-selection); [the call frame](../LMX_semantics.en.md#call-frame-20261115).

### OP10 — Demand evaluation performs the producing operation once

```lmx
source:
    int: reads := 0
    return: int
    next:
        node\int\reads += 1
        return: node\int\reads

sink:
    int: x scratch := 100
    return: int
    inspect:
        return: x * 100 + scratch

demand:
    return: int
    demo:
        return: sink\inspect(10 * scratch := source\next() + 3)
```
From a fresh graph, two successive `demand\demo()` calls return **4004** and
**5005**; `source\int\reads` becomes **2**. Each call calculates its whole assignment
RHS, records `4` or `5`, and supplies `40` or `50` as its one positional actual.
Neither late walker traversal nor native lowering repeats the source call.

Source: [demand, once-only and the table of effects](../LMX_semantics.en.md#assignment-inside-expression).

### OP11 — Short circuit skips a whole effectful application

```lmx
effects:
    int: calls := 0
    return: int
    tick:
        node\int\calls += 1
        return: 1
    demo:
        int: a := 0 && tick(), b := 1 || tick()
        return: a * 10 + b
```
`effects\demo()` returns **1**, leaving `effects\int\calls = 0`.

Add two source-level expression cases with an existing local `x = 8`:

| Expression | Result | Final x |
|---|---:|---:|
| `0 && (x := 41)` | 0 | 8 |
| `1 \|\| (x := 41)` | 1 | 8 |

Also place the entire OP01 operand application with an effectful argument inside
the skipped right side. Neither the operand method nor its argument producer may
run. Parentheses alone are not an eager-evaluation instruction.

Source: [short-circuiting](../LMX_semantics.en.md#assignment-inside-expression); [observations D06–D08, D13](../LMX_semantics.en.md#operand-observations).

<a id="op12--a-while-condition-repeats-evaluation-not-a-cached-first-result"></a>
### OP12 — A while condition repeats evaluation, not a cached first result

```lmx
stream:
    int: reads := 0
    return: int
    next:
        node\int\reads += 1
        if: node\int\reads <= 3
            return: node\int\reads * 5
        return: -1

scanning:
    return: int
    demo:
        int: c := 0, total := 0
        while: (c := stream\next()) != -1
            total += c
        return: total * 100 + stream\int\reads * 10 + (c = -1)
```
With a fresh stream, `scanning\demo()` returns **3041**:
three body executions add `5 + 10 + 15 = 30`; four condition evaluations call
`next`; the final `c` is `-1`. Each condition evaluation performs one assignment
and one read. `c` is the surrounding callable's activation-local place; the loop
does not publish it into the callable's parent graph.

Source: [the `while` condition](../LMX_semantics.en.md#assignment-inside-expression).

### OP13 — Adjacent precedence levels must be distinguished

Evaluate these in a profile that supports the written operations. Assertions are
external harness expectations, not a proposed new LMX assertion syntax.

| Expression | Expected | Boundary tested |
|---|---:|---|
| `3 + 4 * 5` | 23 | Multiplication before addition |
| `(3 + 4) * 5` | 35 | Written group |
| `7 - 2 - 1` | 4 | Left-associative subtraction |
| `48 / 4 / 3` | 4 | Left-associative division |
| `3 << 1 + 1` | 12 | Addition before shift |
| `1 < 2 << 2` | 1 | Shift before relation |
| `1 = 3 > 2` | 1 | Relation before equality |
| `2 & 1 = 0` | 0 | Equality before bitwise AND |
| `6 ^ 3 & 1` | 7 | Bitwise AND before XOR |
| `1 \| 3 ^ 1` | 3 | XOR before bitwise OR |
| `2 \| 0 && 0` | 0 | Bitwise OR before logical AND |
| `1 \|\| 0 && 0` | 1 | Logical AND before logical OR |
| `-3 ** 2` | -9 | Power before its left unary minus |
| `(-3) ** 2` | 9 | Written negative-base group |
| `3 ** 2 ** 3` | 6561 | Right-associative power |
| `2 * 3 ** 3` | 54 | Power before multiplication |
| `3 ** -2` | Group as `3 ** (-2)` | Right unary operand; numeric result is not specified by this precedence rule |

With known writable `a`, `b`, `c`, test `a := b := 7`: both places become 7.
Test `c := (a := 4) + (b := 6) * 3`: the final values are `a = 4`, `b = 6`,
`c = 22`. The integer examples avoid overflow and division-domain differences.

Source: [precedence and associativity](../LMX_semantics.en.md#assignment-inside-expression); [G] §21.

### OP14 — sys\name consumes spelling, not the value of the identifier

| Expression / setup | Expected string contents | Required absence of effects |
|---|---|---|
| `sys\name(not_declared_here)` with no declaration | `not_declared_here` | No lookup failure |
| `sys\name(sample)` with `sample = 52` | `sample` | No integer-to-string conversion |
| Exact identifier `` `sample` `` (see source below) | `60 73 61 6D 70 6C 65 60` (hex) | Full written token |
| Exact identifier with a space (see source below) | `` `two words` `` | Both enclosing backticks and the space are retained |
| Exact identifier containing a backtick pair (see source below) | `60 61 60 60 62 60` (hex) | Both bytes of the internal pair are retained |
| Exact token consisting of two backticks (see source below) | `60 60` (hex) | Length 2 |
| `sys\name(selected)` where selected points to `actions\next` | `selected` | No invocation and no lookup of the target's name |

The actual LMX spellings for the exact-identifier cases are:

```lmx
sys\name(sample)
sys\name(`sample`)
sys\name(`two words`)
sys\name(`a``b`)
sys\name(``)
```
Each result is one ordinary `Array<char>`, with its exact length and no additional
NUL element. Passing the result as an actual passes one array, not one actual per
character. Do not assert address identity between independently obtained strings;
this directive promises their contents, not a new identity guarantee.

Negative cases: `sys\name(52)` and `sys\name("sample")` do not supply the single
written identifier required by this receiver. `sys\name` is not a general
stringification operation.

Source: [`sys\name`](../LMX_semantics.en.md#string-identifier).

### OP15 — sys\priority consults the same operand description without invoking it

With OP01's `numeric_ops` imported:

```lmx
sys\priority("subtract") = sys\priority("+")
```
Expected **1**. The query `` sys\priority(sys\name(`+`)) `` supplies the distinct three-byte key `60 2B 60`. It resolves an admitted operation of that name or produces a normal lookup refusal.

Create a separate `Array<char>` with the content `subtract` and use it as the
query argument: the result must be identical even though its address differs
from the canonical identifier string. The query must not execute `subtract` or
need usable `left/right` values. Instrument a variant method body to record any
invocation; the count must remain zero.

Negative cases:

| Query target | Expected |
|---|---|
| Undeclared `no_such_operand` | Ordinary resolution failure; no default priority |
| An ordinary callable missing the operand header | No invented operand priority |
| Same-named structures without an explicit index | Require explicit indexed selection; do not choose a target by trying argument readings |

Source: [`sys\priority`](../LMX_semantics.en.md#expression-priority).

### OP16 — Structural discovery and positional signature identity

Start with OP01 and apply one mutation per independent fixture:

| Mutation | Expected behavior |
| --- | --- |
| Remove `operatorPriority` | No complete operator template; no hidden priority |
| Make the required priority unavailable | Diagnose when needed, without executing unrelated arguments |
| Remove the initial `lmx` input and replace both side types with `int` | No operator template |
| Use `required: left` | Suffix and infix use are admitted |
| Use `required: right` | Prefix and infix use are admitted |
| Remove `required` | All three forms pass the input check. Test with a body that handles missing sides |
| Rename both sides throughout DATA and CODE | The positions and requirements are unchanged |
| Remove the result contract but demand a numeric result | An operator header alone does not supply a result |
| Repeat a variable declaration at the same level | Reject; no last-declaration-wins rule |
| Declare two same-named structures | Retain both; select the intended occurrence explicitly by index |

```lmx
OperandPair :: (@: first second; return: int)
SamePair :: (@: a b; return: int)
WithInitializer :: (int: x := source\next(); return: int)
PlainInput :: (int: y; return: int)
```

The first two signatures have the same positional type requirements; variable
names and initializer spelling do not participate in signature identity.
`WithInitializer` and `PlainInput` both retain one `int` input. Extraction follows
frame-variable requirements even though the source declaration with `source\next()`
is structurally represented in the graph. It does not execute that initializer.
Ordinary structure definitions inside the description add no input places.

A named call maps actuals into the target's already established DATA slots in
their recorded order. It never chooses another same-named target by trying a
different expression interpretation. A same-position named actual advances the
positional cursor; an out-of-position named actual disables later positional
supply. An omitted ordinary input follows the call-frame rules. An absent
operator side receives a fresh `nil` even if a previous value is visible.

Source: [signatures](../LMX_semantics.en.md#fn-signature); [call frame](../LMX_semantics.en.md#call-frame-20261115).

### OP17 — The clean graph remains the written graph

Use OP08 and OP10 as semantic probes, with a harness snapshot of their parsed
source before execution. Compare after each of two executions:

1. Existing written container boundaries, direct field counts, order and parent
   relationships are unchanged.
2. OP08's ungrouped assignment does not acquire an invented parenthesized
   container; its explicitly grouped sibling retains the written container.
3. A reached assignment's saved working result is not appended as a permanent
   field to the clean graph.
4. Subsequent execution repeats demanded effects; an earlier result does not
   replace an executable source occurrence.
5. A skipped operand occurrence remains skipped in its current execution.

Compare logical structure, not incidental allocator addresses or caches outside
the source representation. The program's explicit graph writes remain observable
and are not grounds for rejecting a correct implementation; choose snapshots of
the code occurrences, not of the deliberately mutated meter state.

Source: [expressions and demand](../LMX_semantics.en.md#assignment-inside-expression); [operand discovery](../LMX_semantics.en.md#operand-receiver); [G] §§12–14.

### OP18 — Native/interpreted equivalence includes types and effects

Run OP01, OP03–OP06, OP08 and OP10 through the interpreter and every applicable
prepared native path. Compare returned logical type/value, actual count,
assignment target and producer-call count. Do not add runtime admission checks
to native paths whose contract already performed them at construction.

For the nested numeric operation, inspect the reference presented to the next
operand. It must address a real typed value with a direct canonical TypeRef
immediately preceding that value, using `sizeof(TypeRef)` and proper alignment; it must not be a naked C temporary represented
as a typed graph cell by assumption. An existing suitable record may be reused:
the test must not demand allocation or copying of every intermediate result.

For OP06's reference result, compare the same logical reference behavior in both
dispatch paths. Interpreter-internal result records must not change the public
number of dereferences.

Source: [references and storage](../LMX_semantics.en.md#operand-storage); [`sys\eval`](../LMX_semantics.en.md#expression-eval); [demand](../LMX_semantics.en.md#assignment-inside-expression); [observations](../LMX_semantics.en.md#operand-observations); [binding in the executors](../LMX_semantics.en.md#binding-executors).


<a id="validation"></a>
## V. Validation, mocks, catch, and integration self-testing

The four complete checker programs have explicit result oracles. V05 checks the current separated construction, build-test and reached-admission phases summarized in Q01.

### V01. Full-string validation: the earlier RegEx question

The requirement is exactly two uppercase ASCII letters, a hyphen and two decimal digits. The entire string is consumed. This is an ordinary value checker; no RegEx subsystem or altered meaning of `satisfies` is introduced.

```lmx
TicketCode:
    []char: candidate
    return: int
    accepts:
        if: length(candidate) != 5
            return: 0
        if: candidate[0] < 'A' || candidate[0] > 'Z'
            return: 0
        if: candidate[1] < 'A' || candidate[1] > 'Z'
            return: 0
        if: candidate[2] != '-'
            return: 0
        int: position := 3
        while: position < 5
            if: candidate[position] < '0' || candidate[position] > '9'
                return: 0
            position += 1
        return: 1
```
| Direct invocation | Expected result | What it distinguishes |
|---|---:|---|
| `TicketCode\accepts("AB-09")` | 1 | Accepted shape and values |
| `TicketCode\accepts("QZ-70")` | 1 | Second positive input |
| `TicketCode\accepts("")` | 0 | Length checked before indexing |
| `TicketCode\accepts("AB-9")` | 0 | Missing digit |
| `TicketCode\accepts("AB-090")` | 0 | Trailing character is not ignored |
| `TicketCode\accepts("ab-09")` | 0 | Letter range is explicit |
| `TicketCode\accepts("AB-0X")` | 0 | Final digit is actually checked |
| `TicketCode\accepts("XAB-09Y")` | 0 | No implicit substring search |
| `TicketCode\accepts("AB\00009")` | 0 | Length-bearing string; embedded NUL is data and fails the separator check |

Fixtures use the ASCII target text profile. The structural interface of these strings is the same; their contents produce different checker verdicts. `satisfies` establishing a suitable character-array input does not by itself establish the required character values. This checker is checked through direct ordinary calls in this suite; its association with automatic `test` scheduling is a separate case below.

**Basis:** the example of [the positional branch of `satisfies`](../LMX_semantics.en.md#fn-satisfies) uses `[]char:`; [G] §6 gives character constants and string rules; [S] §§7–8 distinguishes interface checks and concrete value tests; [S] §17 gives `length` and indexing.

### V02. A mock is an ordinary dependency of the actual candidate

The real candidate computes a reading multiplied by a supplied gain. The checker substitutes only the source of readings and verifies both the result and the number of reads.

```lmx
Measurement:
    int: gain
    @: read
    return: int
    sample:
        return: read() * gain
    biased:
        return: read() * gain + 1
    reads_twice:
        int: discarded := read()
        return: read() * gain

SamplingCheck:
    @: candidate
    int: calls := 0
    return: int
    fixed_read:
        node\int\calls += 1
        return: 7
    check:
        node\int\calls := 0
        int: result := candidate(gain := 4, read := fixed_read)
        return: result = 28 && node\int\calls = 1
```
| Direct invocation | Verdict | `SamplingCheck\int\calls` afterward |
|---|---:|---:|
| `SamplingCheck\check(candidate := Measurement\sample)` | 1 | 1 |
| `SamplingCheck\check(candidate := Measurement\biased)` | 0 | 1 |
| `SamplingCheck\check(candidate := Measurement\reads_twice)` | 0 | 2 |
| Repeat the first call | 1 | 1 |

The actual candidate is invoked. The checker explicitly supplies `read := fixed_read` and `gain := 4`; no local exists only to provide a matching dynamic name. The mock's count is explicit stored state accessed through `node\int\calls`; the test does not depend on an accidental transitive writable alias.

The third candidate deliberately returns the correct number while doing the wrong amount of work. Checking the return value alone would miss it. The checker does not replace the candidate with a mock candidate; it replaces a dependency of that candidate.

**Basis:** [autofill](../LMX_semantics.en.md#binding-autofill), [the chain of calls](../LMX_semantics.en.md#binding-chain) and [explicit paths](../LMX_semantics.en.md#binding-fallback); P1 Strategy and Observer; [S] §7. These are direct ordinary calls, so their verdicts follow their written invocations.

### V03. Expected recoverable failure is an explicit checker branch

```lmx
UnavailableSensor:
    return: int
    read:
        throws: NoSample
        throw: NoSample()
    zero:
        return: 0

FailureCheck:
    @: candidate
    return: int
    check:
        candidate()
        return: 0
        catch:
            NoSample:
                return: 1
```
`FailureCheck\check(candidate := UnavailableSensor\read)` returns **1**. Replacing the candidate by `UnavailableSensor\zero` returns **0**: a normal return is not the expected failure. A different declared failure is not silently treated as success; test it through the normal failure/exit contract.

The handler is adjacent to the code it checks. There is no wrapping `try` construct, and a diagnostic assertion is not used for ordinary candidate rejection.

**Basis:** [S] §7 and §15; P1 Iterator and Visitor show the same handler style under current callable notation.

### V04. Integration self-test: command, feedback, reset, feedback

This checker can be passed either a deterministic test device or the actual connected device implementation. It exercises the supplied device through its real methods. The deterministic device below makes the test itself reproducible; it is not a claim that real hardware was exercised here.

The requested scenario is: turn the indicator on, observe it on, turn it off, observe it off. Commands acknowledge receipt separately from the observed state. The test performs the final off command even when the first observed state is wrong, since this is explicitly part of this scenario.

```lmx
Indicator:
    int:
        command
        fault := 0
        commanded := 0
        sensed := 0
        writes := 0
        reads := 0
        trace := 0
    return: int
    set:
        node\int\commanded := command
        node\int\writes += 1
        node\int\trace := node\int\trace * 10 + command
        if: node\int\fault = 0
            node\int\sensed := command
        if: node\int\fault = 1
            node\int\sensed := 0
        if: node\int\fault = 2
            node\int\sensed := 1
        return: 1
    observe:
        node\int\reads += 1
        node\int\trace := node\int\trace * 10 + 2
        return: node\int\sensed

Commissioning:
    @: candidate
    return: int
    check:
        int:
            on_ack := candidate\set(command := 1)
            on_seen := candidate\observe()
            off_ack := candidate\set(command := 0)
            off_seen := candidate\observe()
        return: on_ack = 1 && on_seen = 1 && off_ack = 1 && off_seen = 0
```
For each row, create a fresh candidate with `@: device := (merge(@Indicator, (int: fault := F)))`, where F is the row's fault value, and call `Commissioning\check(candidate := device)` with that reference.

| Fault | Meaning in this fixture | Verdict | Final `commanded` | Final `sensed` | Writes / reads | Trace |
|---:|---|---:|---:|---:|---|---:|
| 0 | Feedback follows the command | 1 | 0 | 0 | 2 / 2 | 1202 |
| 1 | Feedback remains off | 0 | 0 | 0 | 2 / 2 | 1202 |
| 2 | Feedback remains on | 0 | 0 | 1 | 2 / 2 | 1202 |

Trace digits mean command-on, observation, command-off, observation. Both faulty candidates acknowledge both commands with 1. The checker still rejects them because it validates feedback. This catches a misleading implementation that validates command acceptance alone.

The check's visible side effects are intentional. There is no implicit rollback, hidden device clone, or mandatory mock layer. After success the explicitly requested final state is off. An alternative scenario that must preserve an earlier state must explicitly read and restore that state; it is a different test.

For a connected implementation, bind `candidate` to the real supplied object with compatible `set` and `observe` operations. The same test then checks those real operations and their returned observations. Whether the observation comes from a physical sensor or merely a software command register is part of that implementation's stated contract; the language cannot turn an ACK into physical feedback.

**Basis:** P1 Observer, P2 State/Bridge, P3 Mediator; [S] §7 actual-candidate checking and §8 foreign-resource validity. The exact four-action scenario and numeric fault model are test data proposed here, not new language rules.

### V05. `test` association and the current execution phases

The ordinary receiver `test: op checkIncrement` associates the receiving place with an ordinary checker. The checker receives the actual candidate and returns `int` 1/0. The current [SEM] §7 and `explicit-compilation` contract separate interface construction, the build-test stage after L1/C generation and before machine compilation, and reached runtime admission. Q01 below records those phases; the old list of contradictory source-snapshot quotations is no longer the governing contract.

Use one fresh visible counter per independent fixture. Instrument the existing build/admission harness rather than inventing a new language API:

| Fixture | Required observation |
|---|---|
| Construct a graph containing a candidate/checker association, with no executing code | Checker count `0`; no candidate body or computed default is run by interface matching |
| In the explicit build-test stage, reach one ordinary successful checker invocation | Count `1`; its effects are real and failure would prevent accepting that build |
| Put a `test` record in an unconsumed nested DATA branch | Its mere presence causes no checker call and no recursive test-discovery pass |
| Explicitly invoke the same direct checker twice | Count `2`: these are direct method calls, not requests to reuse a cached `satisfies` result |
| Enter compiled L2 with no explicit `satisfies` call | No automatic runtime `satisfies` call |
| Execute a reached native L3 operation | Maximal checks, reusing applicable cached `satisfies` results |
| Execute a reached interpreted call | Standard `satisfies` checks used fields at every nesting level explicitly accessed by Consumer |
| An uncached receiving check has checkers returning `1`, then `0`, then `1` | Only the first two run; the receiving check fails |
| Candidate advertises a different permissive checker | It does not replace the receiver's required checks |

The `satisfies` result, including executed `test` checks, is cached; results established during compilation are already in the cache. An empty set of checks supplies no behavioral evidence. Running a checker completes the admission already in progress; recursively encountering that same unfinished admission is not a pass. Expected recoverable failures use ordinary `catch`; arbitrary exceptions and diagnostic failures are not successes. The checker's own calls use ordinary native/walker dispatch, so a build-test entry through the interpreter does not force every candidate/dependency call through the walker.

Report build-test calls, reached runtime admission events and explicit checker invocations separately. Their counts come from the exercised fixture's specified events; the phrase “two uses” alone does not identify two new admission events. Effects such as V04's device commands are not automatically cloned or rolled back.


<a id="patterns"></a>
## P. Twenty-three complete design-pattern scenarios

Each program is independent and gives a new scenario, entry, and exact expected observations. The source references P1/P2/P3 designate the attached pattern guides.

### P01 — Iterator: zero is an element

```lmx
EvenSamples:
    int:
        position := 0
        requests := 0
    return: int
    next:
        throws: Stop
        node\int\requests += 1
        if: node\int\position >= 3
            throw: Stop()
        node\int\position += 1
        return: node\int\position - 1
    demo:
        node\int\position := 0
        node\int\requests := 0
        int: total := 0
        LoopTools\iterate: int: item := EvenSamples\next()
            item *= 2
            total += item
        return: total

LoopTools:
    @: iteration body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()
```
**Entry:** `EvenSamples\demo()` → **6**, on repeated runs as well. Three body executions receive 0, 1, 2 before doubling; final stored `position=3`, `requests=4`, including the exhaustion call. Passing the declaration must not eagerly execute `next`. **Basis:** [P1] §1; declaration-argument directive §3.

### P02 — Strategy: explicit selection versus a ready default

```lmx
Pricing:
    int: amount
    lmx: operation := @twice
    return: int
    twice:
        return: amount * 2
    thrice:
        return: amount * 3
    apply:
        return: operation(amount)
    demo:
        lmx: selected := @thrice
        int:
            ordinary := apply(4)
            explicit := apply(4 selected)
            ordinary_again := apply(4)
        return: ordinary * 100 + explicit * 10 + ordinary_again
```
**Entry:** `Pricing\demo()` → **928**, encoding **8, 12, 8**. Passing `thrice` affects only the middle call. The last call again uses `twice` because the suspended caller's formal remains unchanged. **Basis:** [P1] §2; binding directive §6.1.

### P03 — Factory Method: retained products outlive prototype changes

```lmx
Packet:
    int: payload := 0
    return: int
    read:
        return: payload
    create:
        return: Packet
        small:
            Packet\int\payload := 6
            return: (merge(@Packet, ()))
        large:
            Packet\int\payload := 14
            return: (merge(@Packet, ()))

PacketClient:
    @: product := @Packet
    return: int
    consume:
        return: product\read() + 1
    demo:
        import: @Packet
        @: first := create\small(), second := create\large()
        Packet\int\payload := 99
        return: consume(first) + consume(second)
```
**Entry:** `PacketClient\demo()` → **22**. The retained products read **6** and **14**, despite the prototype's final payload **99**; another demo call repeats the same result. **Basis:** [P1] §3; explicit store before copy, ordinary const-declaration import.

### P04 — Adapter: equal types do not erase positional meaning

```lmx
OldDifference:
    int: subtrahend minuend
    return: int
    calculate:
        return: minuend - subtrahend

Difference:
    int: minuend subtrahend
    return: int
    calculate:
        return: OldDifference\calculate(subtrahend minuend)
    demo:
        int: adapted := calculate(13 5), direct := OldDifference\calculate(13 5)
        return: adapted * 10 + direct
```
**Entry:** `Difference\demo()` → **72**, from adapted **8** and direct **−8**. The adapter delegates with reverse actual positions; it must not be optimized into forwarding the original positional list unchanged. **Basis:** [P1] §4.

### P05 — Observer: duplicate subscriptions remain two calls

```lmx
Events:
    int:
        value
        last := 0
        total := 0
        deliveries := 0
    lmx:
        first := @remember
        second := @accumulate
    return: int
    remember:
        node\int\deliveries += 1
        node\int\last := value
    accumulate:
        node\int\deliveries += 1
        node\int\total += value
    notify:
        node\lmx\first(value)
        node\lmx\second(value)
    demo:
        node\int\last := 0
        node\int\total := 0
        node\int\deliveries := 0
        node\lmx\first := @remember
        node\lmx\second := @accumulate
        notify(-2)
        notify(5)
        int: subtotal := node\int\total
        node\lmx\second := @remember
        notify(7)
        return: subtotal * 100 + node\int\last * 10 + node\int\total
```
**Entry:** `Events\demo()` → **373**. After the first two events, `(last,total,deliveries)=(5,3,4)`; after notifying two stored `remember` references, the final state is **(7,3,6)**. There is no implicit deduplication of equal callable references. **Basis:** [P1] §5.

### P06 — Decorator: copied inputs along a wrapper chain

```lmx
Filters:
    int: sample
    return: int
    base:
        return: sample * 2
    plus_one:
        return: base(sample) + 1
    finish:
        return: plus_one(sample) * 3
    demo:
        int: first := finish(4)
        return: first + finish(4)
```
**Entry:** `Filters\demo()` → **54**; `Filters\finish(4)` → **27**. Each chain yields **8 → 9 → 27**, using explicit numeric arguments, with no publication of activation-local `sample` into the graph. **Basis:** [P1] §6.

### P07 — Command through an intermediary

```lmx
Edits:
    int: value := 5
    return: int
    actions:
        lmx: command := @add_two
        add_two:
            value += 2
        twice:
            value *= 2
        invoke:
            command()
    demo:
        actions\invoke()
        actions\invoke(@actions\twice)
        return: value
```
**Entry:** `Edits\demo()` → **14**, again on repeat. The actions use the free lexical name `value` in the active `demo` frame. It changes **5 → 7 → 14**. Each invocation of `demo` gets its own initial value. **Basis:** [P1] §7; binding directive §§6.2–6.4.

### P08 — Template Method: replace one step, preserve the sequence

```lmx
Transform:
    int: value
    lmx:
        prepare
        finish
    return: int
    increment:
        return: value + 1
    twice:
        return: value * 2
    square:
        return: value * value
    execute:
        value := prepare(value)
        return: finish(value)
    demo:
        int: first := execute(2, @increment, @twice)
        return: first + execute(2, @increment, @square)
```
**Entry:** `Transform\demo()` → **15**. The two calls prepare **3**, then return **6** and **9**; the second call begins with explicit **2**, not the first call's modified local value. **Basis:** [P1] §8.

### P09 — Visitor: caller action and lexical fallback

```lmx
Nodes:
    return: int
    on_number:
        throws: NoAction
        throw: NoAction()
    on_pair:
        throws: NoAction
        throw: NoAction()
    Number:
        int: value := 6
        return: int
        accept:
            throws: NoAction
            context: lmx: on_number
            return: on_number()
    ---
    Pair:
        int: left := 2, right := 7
        return: int
        accept:
            throws: NoAction
            context: lmx: on_pair
            return: on_pair()

Summing:
    return: int
    on_number:
        context: int: value
        return: value
    on_pair:
        context: int: left right
        return: left + right
    demo:
        int: result := 0
        result := Nodes\Number\accept()
        result += Nodes\Pair\accept()
        catch:
            NoAction:
                result := -1
        ---
        return: result
```
**Entry:** `Summing\demo()` → **15**, from 6 + 9. In a separate negative fixture remove only `Summing\on_number`; the same entry then returns **−1** through the lexical `NoAction` fallback, without substituting `on_pair`. **Basis:** [P1] §9.

### P10 — State: the current behavior belongs to explicit state

```lmx
Gate:
    return: int
    closed:
        node\lmx\state := @opened
        return: 0
    opened:
        node\lmx\state := @closed
        return: 1
    lmx: state := @closed
    demo:
        @: m := (merge(@Gate, ()))
        int: result := m\lmx\state()
        result += m\lmx\state()
        result += m\lmx\state()
        result += m\lmx\state()
        return: result
```
**Entry:** `Gate\demo()` → **2**. The calls yield **0, 1, 0, 1**. The copy's `closed` and `opened` methods update the same `node\lmx\state` field. Each read through `m\lmx\state` reaches the same copied `lmx` branch. The final state selects `closed` again. **Basis:** [P2] §10.

### P11 — Chain of Responsibility: prove the skipped call

```lmx
Router:
    int:
        value
        trace := 0
    lmx:
        first := @negative
        second := @even
    return: int
    negative:
        node\int\trace := node\int\trace * 10 + 1
        if: value < 0
            return: 1
        return: 0
    even:
        node\int\trace := node\int\trace * 10 + 2
        if: value % 2 = 0
            return: 2
        return: 0
    dispatch:
        int: result := first(value)
        if: result
            return: result
        return: second(value)
    demo:
        node\int\trace := 0
        int:
            a := dispatch(-6)
            b := dispatch(-6, first := @even, second := @negative)
            c := dispatch(7)
        return: a * 100 + b * 10 + c
```
**Entry:** `Router\demo()` → **120**, encoding **1,2,0**; final stored trace is **1212**. The first two requests stop at their first selected handler. The second call swaps its own handlers. The third request again tries `negative` and then `even`. **Basis:** [P2] §11.

### P12 — Composite: changing the original leaf does not change the tree

```lmx
Weight:
    int: value
    return: int
    total:
        return: value

Bundle:
    @:
        left
        right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @:
            a := (merge(@Weight, (int: value := 1)))
            b := (merge(@Weight, (int: value := 4)))
            c := (merge(@Weight, (int: value := 6)))
            inner := (merge(@Bundle, (@: left := b, right := c)))
            tree := (merge(@Bundle, (@: left := a, right := inner)))
        c\int\value := 100
        return: tree\total()
```
**Entry:** `Bundle\demo()` → **11**. The copied tree retains 1, 4 and 6 after the original third leaf changes to 100. **Basis:** [P2] §12.

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; duplicate same-level variable declarations are rejected. [Storage and assignment](../ARRAY_STORAGE.en.md).

### P13 — Proxy: refusal must skip delegation

```lmx
Requests:
    int:
        value
        real_calls := 0
    return: int
    real:
        node\int\real_calls += 1
        return: value * 2
    proxy:
        if: value < 0
            return: 0
        return: real(value)
    demo:
        node\int\real_calls := 0
        lmx: request := @proxy
        int: denied := request(-4), allowed := request(6)
        request := @real
        return: denied + allowed + request(-4)
```
**Entry:** `Requests\demo()` → **4**, from **0 + 12 − 8**; final `real_calls=2`. Its intermediate count is **0** after refusal and **1** after the accepted proxy call. **Basis:** [P2] §13.

### P14 — Facade: explicit zero remains a supplied input

```lmx
DeliveryQuote:
    int: quantity price weight zone
    return: int
    subtotal:
        return: quantity * price
    fee:
        return: weight * 2 + zone * 5
    quote:
        return: subtotal(quantity price) + fee(weight := weight, zone := zone)
    demo:
        int: first := quote(2 7 4 2)
        return: first + quote(0 7 4 2)
```
**Entry:** `DeliveryQuote\demo()` → **50**, from quotes **32** and **18**. In the second call, quantity is explicitly zero; the subtotal is zero and the fee remains 18. **Basis:** [P2] §14; binding directive §6.1.

### P15 — Builder: finished results keep their dimensions

```lmx
Panel:
    int:
        width := 0
        height := 0
    return: int
    area:
        return: width * height
    builder:
        int: value
        return: Panel
        set_width:
            Panel\int\width := value
        set_height:
            Panel\int\height := value
        finish:
            return: (merge(@Panel, ()))
    ---
    demo:
        builder\set_width(2)
        builder\set_height(7)
        @: first := builder\finish()
        builder\set_width(5)
        builder\set_height(3)
        @: second := builder\finish()
        builder\set_width(99)
        return: first\area() + second\area()
```
**Entry:** `Panel\demo()` → **29**, from retained areas **14** and **15**. The workpiece ends with width 99 and height 3. Its area of 297 must not replace either saved area. **Basis:** [P2] §15.

### P16 — Prototype: original and replica diverge in both directions

```lmx
Coordinate:
    int:
        x := 2
        y := 8
    return: int
    score:
        return: x * 10 + y
    demo:
        @: original := (merge(@Coordinate, ())), replica := (merge(original, ()))
        replica\int\y := 1
        original\int\x := 9
        return: original\score() + replica\score()
```
**Entry:** `Coordinate\demo()` → **119**. The original ends at **(9,8)** and returns 98; the replica ends at **(2,1)** and returns 21; source `Coordinate` remains **(2,8)**. **Basis:** [P2] §16.

Each merge copies the scalar records and remaps the method parents. The score methods read the integer fields of their respective copies. External resources and live/native addresses are not cloned by this example.

### P17 — Memento: restore in reverse order

```lmx
Cursor:
    int:
        value
        state := 0
    return: int
    set:
        node\int\state := value
    read:
        return: node\int\state
    history:
        @: snapshot
        return: Cursor
        save:
            return: (merge(@Cursor, ()))
        restore:
            Cursor\int\state := snapshot\int\state
    ---
    demo:
        set(4)
        @: first := history\save()
        set(8)
        @: second := history\save()
        set(12)
        history\restore(snapshot := second)
        int: restored_second := read()
        history\restore(snapshot := first)
        return: restored_second * 10 + read()
```
**Entry:** `Cursor\demo()` → **84**; final source state is 4. Restoring the second snapshot produces 8, then the first produces 4. The snapshots preserve the saved values 4 and 8. read explicitly uses node\int\state, the same graph place written by set/restore, instead of a value in the current call frame. **Basis:** [P2] §17.

### P18 — Bridge: independently vary both selected behaviors

```lmx
Audio:
    int: level
    lmx: output
    return: int
    radio:
        return: level * 2
    speaker:
        return: level * 3
    basic:
        return: output(level)
    boost:
        level += 1
        return: output(level)
    demo:
        lmx: control := @basic, selected := @radio
        int: total := control(2 selected)
        selected := @speaker
        total += control(2 selected)
        control := @boost
        total += control(2 selected)
        selected := @radio
        return: total + control(2 selected)
```
**Entry:** `Audio\demo()` → **25**, from **4,6,9,6**. The four calls supply level 2 separately; boost modifies its own local value, and replacing one selected behavior does not replace the other. **Basis:** [P2] §18.

### P19 — Singleton: both references observe direct writes

```lmx
Configuration:
    int: value := 0
    return: @
    get:
        return: @Configuration

SharedConfiguration:
    return: int
    demo:
        @: first := Configuration\get(), second := Configuration\get()
        first\int\value := 11
        int: seen_from_second := second\int\value
        second\int\value := 4
        return: seen_from_second * 10 + first\int\value
```
**Entry:** `SharedConfiguration\demo()` → **114**, from observations 11 and 4; source `Configuration\int\value` ends at 4. Returning and storing the reference does not implicitly copy its referent. **Basis:** [P3] §19; one provider in one Message is the fixture's scope.

### P20 — Abstract Factory: family selection and independent products

```lmx
Badge:
    int: value
    return: int
    render:
        return: value

Border:
    int: value
    @: badge
    return: int
    render:
        return: value + badge\render()

Day:
    return: @
    badge:
        return: (merge(@Badge, (int: value := 3)))
    border:
        return: (merge(@Border, (int: value := 30)))

Night:
    return: @
    badge:
        return: (merge(@Badge, (int: value := 4)))
    border:
        return: (merge(@Border, (int: value := 40)))

Screen:
    @: factory
    return: int
    render:
        @: badge := factory\badge(), border := factory\border()
        return: border\render(badge := badge)
    demo:
        int: total := render(factory := @Day) + render(factory := @Night)
        @: first := Day\badge(), second := Day\badge()
        first\int\value := 9
        if: second\int\value != 3
            return: -1
        return: total
```
**Entry:** `Screen\demo()` → **77**, from Day 33 and Night 44. Two retained Day badges start at 3; explicitly changing the first to 9 leaves the second at 3. **Basis:** [P3] §20.

### P21 — Flyweight: shared intrinsic data, distinct use positions

```lmx
Glyphs:
    int: kind
    return: @
    immutable: thin: int: width := 2
    immutable: thick: int: width := 3
    get:
        if: kind = 0
            return: @thin
        return: @thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\int\width * 10 + position
        demo:
            @:
                first := get(0)
                second := get(0)
                third := get(1)
            return: render(first, -1) + render(second 4) + render(third 2)
```
**Entry:** `Glyphs\drawing\demo()` → **75**, from **19,24,32**. `first` and `second` have the same referent, `third` has a different one; a separate negative fixture attempting `first\int\width := 99` must be rejected by the immutable contract. **Basis:** [P3] §21; negative position is ordinary arithmetic, not an array index.

### P22 — Mediator: copied wiring and two independent rooms

```lmx
Room:
    control:
        int: enabled := 0
        toggle:
            node\int\enabled := 1 - node\int\enabled
            notify(event := 1)
    ---
    fan:
        int: running := 0
        stop:
            node\int\running := 0
            notify(event := 2)
    ---
    int: event
    notify:
        if: event = 1
            fan\int\running := control\int\enabled
        if: event = 2
            control\int\enabled := 0

Rooms:
    return: int
    demo:
        @: first := (merge(@Room, ())), second := (merge(@Room, ()))
        first\control\toggle()
        int: on := first\control\int\enabled * 10 + first\fan\int\running
        first\control\toggle()
        first\fan\stop()
        if: second\control\int\enabled != 0 || second\fan\int\running != 0
            return: -1
        return: on
```
**Entry:** `Rooms\demo()` → **11**. First room flags are **(1,1)** after the first toggle and **(0,0)** after the second and stop; second room and prototype remain **(0,0)**. Mediator path stores cause no new notifications or recursive notification loop. **Basis:** [P3] §22.

### P23 — Interpreter with one expression in several activation contexts

As in the [Interpreter comparison](23_interpreter_comparison.md), the parent
declares the common type input, two required sides and the result type once.

```lmx
Operands:
    lmx: T
    T: left
    operatorPriority: "+"
    T: right
    required: left right
    return: T
    add:
        return: left + right
    Calculation:
        int: n
        return: int
        calculate:
            return: (n add 4) add n
        demo:
            int:
                zero := calculate(0)
                negative := calculate(-3)
                positive := calculate(8)
                repeated := calculate(8)
            if: positive != repeated
                return: -999
            return: zero + negative + positive
```
**Entry:** `Operands\Calculation\demo()` → **22**. The calls yield **4, −2, 20, 20**. The calculated expression is the regression variant `(n + 4) + n`; the compact comparison's `(n + 3) + n` with inputs `2` and `5` yields `7 + 13 = 20`.

The nested calculation finds `add` through the ordinary lexical namespace.
Each addition first receives the common type descriptor, then the two operand
values. Check that each demanded value is prepared once and that the second
call uses its own `n`. The expression graph retains no cached activation value.

**Basis:** [P3] §23 and [operator discovery](../LMX_semantics.en.md#operand-receiver).


<a id="graph"></a>
## G. Source graph, local state, copying, arrays, and persistence

These cases extend the earlier discussions about `int: i := getValue()`, one representation for code and data, `merge`, array/Structure identity, and image-like persistence. The current binding norm governs: own locals have no write-back, and explicit graph paths mutate graph places. Source snippets are independent unless a case says to reuse a fixture.

### G01 — A computed input survives writes to the local variable

**Kind:** source case. **Sources:** [SEM] §12, `call-frame-20261115`, `path-reads-no-execution`, `flush-receiver-contract`; [binding in the executors](../LMX_semantics.en.md#binding-executors).

```lmx
ReadSource:
    int: calls := 0
    return: int
    next:
        node\int\calls += 1
        return: 40 + node\int\calls

ComputedInput:
    int: value := ReadSource\next()
    return: int
    changeLocal:
        int: seen := value
        value := 99
        return: seen

ComputedProbe:
    return: int
    run:
        ReadSource\int\calls := 0
        int: first := ComputedInput\changeLocal(), second := ComputedInput\changeLocal()
        return: first * 100 + second
```
**Invoke:** `ComputedProbe\run()`.

**Expected:** `4142`; `ReadSource\int\calls = 2`. Each call has its own `value`. The written initializer `ReadSource\next()` remains in the source graph, and neither local assignment stores `99` into that initializer. Compare the written declaration, executable bodies and their source reference identities before and after. A serializer may follow the reference to `ReadSource`, whose counter intentionally changes: do not require equality of that entire reachable serialization. Ignore native registration metadata when comparing source forms.

**Distinguishing mutation:** publish the local `value` back into the declaration on return. The second invocation would cease to evaluate the original initializer; this test must catch that.

### G02 — Explicit initialization adjacent to use

**Kind:** source case; reuses `ReadSource` from G01. **Sources:** [SEM] §§9, 12; [binding](../LMX_semantics.en.md#binding-places) and [declaration levels](../LMX_semantics.en.md#shadowing-levels).

```lmx
LocalInitialization:
    return: int
    run:
        ReadSource\int\calls := 0
        int: i
        i := ReadSource\next()
        i += 3
        return: i
```
**Expected:** `LocalInitialization\run()` returns `44`; the producer runs once. No field named `i` is added to `LocalInitialization`, to `ReadSource`, or to a hidden persistent data graph. The source already contains the declaration and assignment forms; inspecting them does not reveal an activation's stored `44`.

**Negative variant:** remove `int: i` and provide no valid own, caller, or fallback place named `i`. `i := ...` must not invent a field or declaration. Refuse the unresolved assignment under the ordinary rules.

<a id="g03--copy-preserves-the-stored-target-addresses"></a>
### G03 — Copy preserves the stored target addresses

**Kind:** source case plus identity observation. **Sources:** [SEM] §20; [L2] §13.

```lmx
SharedValue:
    int: value := 7

SharedPair:
    @:
        left := @SharedValue
        right := @SharedValue

SharingProbe:
    return: int
    run:
        @: copied := (copy(@SharedPair))
        copied\@\left\int\value := 21
        return: copied\@\right\int\value * 100 + SharedValue\int\value
```
**Expected:** `SharingProbe\run()` returns `2121`. The new storage slots hold
the same target addresses as the source. Both copied fields and `SharedValue`
therefore observe value `21`. Slot names belong to the new slots; the pointed
records and their parents were not cloned. An explicit independent-state
constructor is a separate operation and is not a hidden phase of copy.

### G04 — A copied cycle still addresses its original target

**Kind:** source case plus identity observation. **Sources:** [SEM] §20; [L2] §13.

```lmx
Ring:
    int: value := 3
    @: self := 0

RingProbe:
    return: int
    run:
        Ring\@\self := @Ring
        @: copied := (copy(@Ring))
        copied\@\self\int\value := 8
        return: copied\@\self\int\value * 10 + Ring\int\value
```
**Expected:** `RingProbe\run()` returns `88`. The stored self pointer still
addresses `Ring`; the write changes the original pointed value to `8`.
The copied `value` slot also addresses that same typed value record. Neither
copy nor grouping redirects cycles, invents a new parent or recursively
allocates duplicate records. Copying the finite slot array terminates without
traversing the cycle.

### G05 — Composition replaces a model field and appends new material

**Kind:** source case plus layout observation. **Sources:** [SEM] §20, “Model slots, field matching and ordering”; DP3, DP16–18.

```lmx
RecordModel:
    int:
        width := 2
        height := 3

RecordPatch:
    int:
        height := 5
        depth := 7

RecordProbe:
    return: int
    run:
        @: result := (merge(@RecordModel, @RecordPatch))
        return: result\int\width * 100 + result\int\height * 10 + result\int\depth
```
**Expected:** `RecordProbe\run()` returns `257`; the original fields remain `2`, `3`, `5`, and `7` in their respective source Structures. In the composed model, `width` retains its model position, `height` replaces the matching model field, and `depth` is appended. There is no second competing `height` created by the override.

**Historical analogue:** the case establishes copied composition and replacement of the matching model field. Installing this new Structure into an application branch requires a separate explicit reference assignment; independently retained copies elsewhere do not silently update.

**Field-stream variants:** retain G05's values and add the following independent observations under [composition](../LMX_semantics.en.md#composition):

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; duplicate same-level variable declarations are rejected. [Storage and assignment](../ARRAY_STORAGE.en.md).

For whole structure delivery use an explicit pointer, for example `f(arg0 := @Source)`. No whole/expanded candidate search or sole-argument exception is performed. Keep the copy receiver's source contract separate from the call actual array.

### G06 — Pointer sharing and qualification are separate rules

**Kind:** graph fixture. **Sources:** [SEM] §§20, 22–23.

Build an admitted `independent: immutable` branch `E` and a mutable template `T` with a reference to `E` and an ordinary mutable numeric field `count = 2`. Construct `A = (copy(@T))` and `B = (copy(@T))`.

**Expected:** both references to `E` retain its original address. Mutable
records referenced by copied slots are shared as well: writing the pointed
`count` through A makes B and T observe `8`. Qualification still determines
whether a reached write is legal; it does not turn copy into record cloning.
Independent mutable count records require explicit construction. An invalid
immutable graph is rejected under its normal qualification rules.

### G07 — A Structure and an Array of references expose the same slots

**Kind:** graph/representation fixture. **Sources:** [SEM] §§2, 17; [L2] §§2–4.

Construct a real LMX structure containing three arena value pointers. Keep its `lmx` pointer and assign the permitted `[]@` view. Write the second slot through that raw pointer-array view, then read it through the structure. The reverse implicit conversion from an arbitrary `[]@` is forbidden.

**Expected:** same descriptor identity, same length `3`, same three physical slot positions, and the newly stored reference visible through both. No conversion copy, wrapper descriptor, duplicated element backing, or new parent is produced merely by the view. A field that *contains* an Array reference remains a separate containing field.

**Companion negative check:** a dense `Array<int>` is not reinterpreted as an array of references. Its numeric elements are stored as numeric elements.

### G08 — Multidimensional indexing checks the final linear index

**Kind:** typed-array fixture. **Sources:** [SEM] §17; [L2] §18.

Use a rectangular `2 × 3` integer Array with row-major contents `10, 11, 12, 13, 14, 15` and the declared strides. Verify reads and writes using the implementation's existing typed-Array constructor.

| Access | Linear index | Expected |
|---|---:|---|
| `[0][0]` | 0 | 10 |
| `[1][0]` | 3 | 13 |
| `[0][3]` | 3 | 13, the same element as `[1][0]` |
| `[1][2]` | 5 | 15 |
| `[2][0]` | 6 | L3 implicit failure `interpreter` |
| coordinates whose mathematical linear index overflows the machine index | out of range | failure; no wrap into an in-range element |

For native L2, test offset calculation only within deliberately allocated backing that makes the selected address valid; native L2 has a different checking contract. Do not use an invalid raw pointer dereference as a portable negative test.

### G09 — An L3 element reference survives backing relocation

**Kind:** typed-array/lifetime fixture. **Sources:** [SEM] §17, `l3-array-reference`; [L2] §§2, 18.

Create a numeric Array of length `3`, retain an L3 reference to element `1`, and force a reserve/resize that moves its backing while keeping element `1` within the new length. Store `27` through the retained reference.

**Expected:** the Array descriptor is unchanged and the current backing's element `1` becomes `27`. The L3 reference resolves through descriptor plus index; it does not retain the old storage address. Reserve alone changes no length. After shrinking the Array below index `1`, dereferencing the retained element reference follows the ordinary L3 bounds-failure rule.

No assertion promises to repair an old raw L2 storage address.

### G10 — Serialization saves the current graph and its relationships

**Kind:** codec fixture; use G03 and G04. **Sources:** [SEM] §21, `source-codec`; [L2] §2.1.

Serialize and restore a graph containing: one explicitly changed ready field, one unchanged computed declaration from G01, two references to a shared mutable target, a self-cycle, and an Array. Compare the restored graph by structure, values, and relationships.

**Expected:** the explicit changed value is restored; the unchanged initializer remains a declaration/expression; the two references still share one restored target; the cycle closes within the restored graph; Array length/order/element types survive. Do not compare absolute process addresses. Local `99` from G01 is absent from the saved source declaration.

For a selected Thread, add a same-platform restart case for its serializable call/native tables and binary module/entry identifiers. An arbitrary selected subtree must not silently acquire all external arena tables. A file descriptor or address of a temporary native local is not reconstructed by treating its old numeric value as a portable resource.

### G11 — Taking an address does not turn a source expression into its value

**Kind:** source fixture observation; use G01. **Sources:** [SEM] §12, `computed-field-address`; [L2] §11.

In one active call to `ComputedInput\changeLocal`, obtain `@value`; separately obtain `@ComputedInput\int\value` from an external inspection call before executing the producer.

**Expected:** under the [numeric-address rule](../LMX_semantics.en.md#method-reference-assignment) the explicit `@` operation produces a numeric address. In the first observation that address identifies the selected activation-local integer place, obtaining its value under the ordinary demand rules. In the second it identifies the written source declaration, not the result of `ReadSource\next()`, and does not run that producer. These address observations must not be relabelled as implicit ordinary reference construction. A native local is tested through its declared place/type contract; do not inspect four bytes before an arbitrary C local as if it were an arena record.

### G12 — A factory returns a method of an explicitly prepared copy

**Kind:** source case. **Sources:** [parent and composition](../LMX_semantics.en.md#structural-call); [SEM] §20; [DP1] §3; [DP3] “Reading the examples”.

```lmx
AdderPrototype:
    int: saved := 0
    inputs:
        int: x
        return: int
        add:
            @: owner := parent()
            return: x + owner\int\saved

AdderFactory:
    int: increment
    return: @
    create:
        AdderPrototype\int\saved := increment
        @: instance := (merge(@AdderPrototype, ()))
        return: @instance\inputs\add

ReturnedMethodProbe:
    return: int
    run:
        @: plus5 := AdderFactory\create(5), plus9 := AdderFactory\create(9)
        AdderPrototype\int\saved := 99
        int:
            saved := 1000
            a := plus5(1)
            b := plus9(1)
        return: a * 100 + b
```
**Expected:** `ReturnedMethodProbe\run()` returns `610`, encoding `6` and `10`. The two returned CODE references retain their respective explicitly reconstructed graph owners after both factory activations have ended; neither retains a completed factory frame. The prototype now holds `99`, and the caller's unrelated `saved = 1000` does not override explicit `owner\int\saved`.

`saved` is outside the methods' immediate input data. Consequently `plus5(1, saved := 40)` is an unknown-explicit-input rejection, unlike the true formal-default example B-01. The reference returned by `create` is not an address of its temporary local variable `instance`. The factory initializes the source through `AdderPrototype\int\saved := increment`. Each merge creates a separate owner. Neither method captures a completed factory activation.

<a id="uninit-graph"></a>
### G13 — Literal graph, zero-payload uninit, and the refused graph write

**Kind:** standalone source case plus representation observations by the existing harness. **Sources:** [UNINIT]; [SEM] primitive declarations and activation-local places; [L2] primitive storage.

```lmx
UninitializedGraph:
    int:
        novalue
        zero := 0
    @:
        noReference
        nullReference := 0
    return: int
    numberReady:
        return: novalue != nil
    referenceReady:
        return: noReference != nil
    localWrite:
        novalue := 5
        noReference := 0
        return: novalue
    storeGraph:
        node\int\novalue := 5
        node\@\noReference := 0
        return: node\int\novalue
    requireNumber:
        required: novalue
        return: novalue
    checkZero:
        return: zero = 0 && zero != nil
    checkNull:
        return: nullReference != nil
```
The harness invokes the listed methods without supplying unrelated same-named caller locals. Keep the graph fresh for the main sequence; run rejection variants separately.

| Step | Required observations |
|---|---|
| Construct the clean graph without calling its methods | `novalue` has the `uninit:int` code and no value payload; `noReference` has the corresponding uninitialized-reference code and no value payload. In both records, `sizeof(value) = 0`. Neither record contains an allocated ordinary T cell, a hidden zero, or a complete inner T record. |
| Call `numberReady()` and `referenceReady()` | Both return **0**. |
| Call `checkZero()` and `checkNull()` | Both return **1**: the integer zero and null reference are initialized values, distinct from typed absence. |
| Call `localWrite()` | Returns **5**. Its local integer is 5 and its local reference is null; the two source declarations remain their original zero-payload uninitialized records. |
| Call `numberReady()` and `referenceReady()` again | Both still return **0**; neither assignment was published on return. |
| Translate or interpret `storeGraph()` | Rejected by the translator and the interpreter: `node\int\novalue := 5` and `node\@\noReference := 0` write into the clean graph into records without a value place. The two source declarations stay their original zero-payload uninitialized records. |
| Call `numberReady()`, `referenceReady()`, and `requireNumber()` afterward | `numberReady()` and `referenceReady()` return **0**, and `requireNumber()` refuses at the reached `required`. `zero` and `nullReference` remain their original initialized zeros. |

On a fresh graph, `numberReady(novalue := 0)` returns **1**, while `numberReady(novalue := nil)` returns **0**; neither explicit actual initializes the source field. A fresh `requireNumber()` refuses at the reached CODE `required`; `requireNumber(novalue := 0)` succeeds and returns **0**, while explicit `nil` satisfies the explicit-supply check but is rejected when consumed as the int result. Likewise `referenceReady(noReference := 0)` returns **1** without initializing the source reference.

Inspect the source record's code and value-payload extent through the existing representation fixture. `sizeof(value) = 0` is the payload-size oracle, not a claim that a type code occupies zero bytes or a proposed new spelling of a public `sizeof` receiver. A native frame's local value is tested through the local-place contract; it is not required to contain an arena record before its machine storage.

The clean graph keeps the written declaration and executable forms, with the ordinary terminal primitive representation `{type value}`. A write into the clean graph stores a value only into a record that has a value place: with `int: i := -1`, `S\int\i := 0`. Only the physical write by index replaces a reference in `storage`. The author's clarification of 2026-11-30 withdraws the former fragment replacement of an uninitialized record; this case does not leave it open.

Add a graph fixture with two distinct Lmx structure cells initially pointing at the same `{uninit_int}` fragment. A write into the clean graph through either path is rejected, and both cells still refer to `{uninit_int}`. A physical write by index into one cell replaces only that cell's reference. This guards the copied-owner fixes in P12/P16 and G04.

`copy` creates distinct result slots containing the stored addresses; addressed records and their parents remain shared. `merge` instead constructs a deep graph composition through one common copy map, preserving internal sharing and cycles and remapping copied internal parents under its existing independent/immutable rules. The receiving DATA is not an implicit merge source. Independent mutable state uses fresh declarations or explicit multi-source `merge`; duplicate same-level variable declarations are rejected. [Storage and assignment](../ARRAY_STORAGE.en.md).

**Literal graph and receiver replacement.** Use the existing parser/graph fixture to inspect ordinary valid written `for`, `if`, `merge`, `copy`, and `import` occurrences, including their receiver records, arguments, groups and source order. Each remains exactly its written form: processing a receiver produces namespace results without replacing its source occurrence with an expanded result. The same source-fidelity rule covers terminal primitives; `{type value}` is their direct literal representation, not permission to drop them from the graph. In the clean graph, `parent` and `length` are obtained logically from the source structure; the remaining written material is represented by the pointers in the ordinary Lmx structure array. There is no second hidden graph of program data or callable bodies.

Use this additional standalone source to distinguish legal graph replacement from execution of the old receiver:

```lmx
EditableBranch:
    int: ticks := 0
    return: int
    act:
        if: 1
            node\int\ticks += 1
        return: node\int\ticks
```
On a fresh graph, `EditableBranch\act()` returns **1**. In a separate fresh fixture, replace the written `if` occurrence in `act` with the terminal integer fragment `{int 5}` through the ordinary graph operations. The whole selected fragment is now that integer; the old conditional and increment are absent at that position. After the normal explicit compilation and reset/endturn restart for the changed unit, `act()` returns **0**, because an ordinary standalone integer statement does not increment `ticks`. There is no rule that reserves graph replacement for a separate narrow debugger-only API or forbids replacing a receiver merely because it used to be executable.

Repeat the representation-level replacement with each selected receiver kind and with an ordinary data Structure, using a differently shaped valid graph fragment. Structural replacement itself is allowed; subsequent interpretation, admission or compilation applies the ordinary rules of the new consumer context. A replacement that makes a required argument incompatible can be rejected when consumed without redefining the graph operation as “only replace with the old shape.” Do not execute a stale compiled unit before its specified update boundary or invent automatic repair of old native/raw pointers.

**Program and R0 inspection.** Inspect the resulting program representation and generated entry method, rather than inventing a new source-level boot protocol. The complete written program is the Lmx graph. The accompanying native binary contains methods, not a second repository of program data. Its R0 is an ordinary C method with a **local** pointer to the R0 graph. Running user bodies through the interpreter still uses a binary R0; “interpreted program” does not mean the absence of that binary entry. Reject a separate hidden callable graph, a persistent mirrored data graph, or a fabricated global R0-data object introduced to satisfy this fixture. This does not add `main`, input DATA or automatic root execution to the source R0 contract, and does not mistake ordinary temporary execution locals for another stored program graph.

Trace the interpreter's actual program input and the lifetime of structures it creates while executing and repeating the fixture. Reject a parallel **working graph**, an expanded execution graph, a callable graph, or a materialized namespace graph used in place of the complete written graph, whatever the implementation calls it. Renaming that extra representation a cache or preparing it for each activation does not satisfy the rule. Ordinary ephemeral local values and execution bookkeeping are allowed; graphs explicitly requested by the program's `copy`/`merge` operations remain their ordinary semantic results. Neither is permission to maintain another executable version of the program.

Use B-06's unmarked and receiving `context` declarations as concrete graph controls. Both executor configurations retain its **0,1,1,1** behavior. The interpreter and translator encounter the ordinary written `context` receiver in the complete graph; no second binary or flagged executable graph replaces that source. Inspect that the DATA declaration contributes its ordinary formal position and that a CODE declaration has an own local place. Ordinary binding decisions and generated method code do not form another program graph.

<a id="native"></a>
## N. Execution paths, native entries, explicit recompilation, and cleanup

These are harness cases because selecting a backend, observing machine-entry registration, or advancing a turn is an execution-environment operation. They require no new L3 receiver.

### N01 — One binding result in all four executor combinations

**Kind:** backend matrix. **Sources:** [binding in the executors](../LMX_semantics.en.md#binding-executors); [CORE] §3.3; [CODING] §§13–14.

Run representative cases for explicit own values, autofill copies, direct caller aliases, transitive fallback copies, unmarked receivers and receivers with `context` reading unmarked sources, allowed dynamic writes to marked caller fields and refused writes to unmarked ones, supplied declaration plus body, and imported method parent identity in all four combinations:

| Caller | Callee | Required observation |
|---|---|---|
| interpreter | interpreter | baseline values, places, and effects |
| interpreter | native | identical selected logical places and effects |
| native | interpreter | identical selected logical places and effects |
| native | native | identical selected logical places and effects; direct C call where statically known |

Record `@x` relationships while the activations are alive, not unstable absolute address numbers. Reject a result where a bridge's own locals become the language caller, an alias is replaced by exit-time copy-out, or a fallback copy becomes an alias. This parity claim concerns successful program behavior; the phase-specific admission/test observations in Q01 are kept separate.

Use G13's program/R0 inspection on both interpreted and native configurations: the binary entry remains an ordinary R0 method with a local graph pointer, and the complete source program remains in its graph rather than a hidden parallel data representation.

### N02 — Executable graph edits require explicit compilation and a turn boundary

**Kind:** source fixture plus turn driver. **Sources:** [SEM] §12, `explicit-compilation`, `endturn-receiver`; [L2] §11.1–11.2.

```lmx
RevisionUnit:
    return: int
    target:
        return: 7
    replacement:
        return: 9
    caller:
        return: target() + 1
```
1. Explicitly compile `RevisionUnit` and enter through `caller`; expect `8`.
2. Through ordinary graph editing, replace `target`'s executable return expression with the expression returning `9`. Keep the target occurrence and compatible call contract. Record that the graph changed.
3. Verify that this write itself neither clears native entries nor invokes compilation. **Do not assert an intermediate call result:** the documents leave pre-boundary executable-edit timing unspecified.
4. Successfully execute `sys\compile(@RevisionUnit)`, then reach `sys\endturn()` through the ordinary exit mechanism.
5. Enter `RevisionUnit\caller()` on the next scheduled turn; expect `10`.

No hidden code snapshot or automatic reverse-dependency invalidation is needed to satisfy the case.

### N03 — Recompiling a target alone does not rewrite an old direct caller

**Kind:** compilation dependency fixture; use N02. **Sources:** [SEM] §12, `explicit-compilation`; [CORE] §8.

Keep the old compiled direct caller, change `target`, and compile only the target occurrence. Check generated/registered code: this operation does not rewrite the direct call embedded in old `caller`. Then explicitly compile the common unit containing both and cross the turn boundary; the next call must use the update.

The test must not claim that replacing one target table entry retroactively patches all generated C callers. It also must not require an invented per-dispatch freshness check.

### N04 — Copying a graph containing methods is not a compilation or registration request

**Kind:** native table observation. **Sources:** [SEM] §20, “Native implementation reuse and copied callable occurrences”.

Compile a source Structure containing methods, record the call-table registrations, and obtain `(copy(@Source))` from that graph as a new grouped result.

**Expected:** distinct result storage slots retaining the same stored method and data addresses. Their targets and actual parents remain unchanged. Copy invokes no compiler and creates no new method occurrence requiring a new native registration. Explicit new graph construction, modification and compilation follow their own contracts; copied slots do not imply independently cloned mutable state.

Do not reintroduce the obsolete rule “every merge clears native” or assume “every merged method is immediately registered as native”.

### N05 — Missing native entry and failed compilation

**Kind:** dispatch fixture. **Sources:** [SEM] §§1, 12; [L2] §11.1.

Call admissible L3 code with no suitable native entry: expect its ordinary interpreter result and zero implicit compiler invocations. Separately request explicit compilation of a malformed/incompatible edited graph: expect compilation diagnostics and no newly registered successful entry for the failed attempt. Do not report failure as a successful interpreter retry of a partially executed native call.

### N06 — Cleanup, return, and endturn have distinct effects

**Kind:** control-flow fixture. **Sources:** [SEM] §§14–15; [L2] §11.2.

Register two cleanups in order A then B; each appends its letter to an explicit observable log. Use a nested caller with its own cleanup C.

- On an ordinary return from the inner call, expect B then A; C runs only when its own scope exits.
- On an exit crossing both activations, including `sys\endturn()`, expect B, A, C. The endturn call never returns to its next statement, and ordinary catch does not intercept it.
- A value-return expression is evaluated once before cleanup. If cleanup changes an explicitly addressed variable afterward, it does not recompute that returned scalar.
- A reference result retains target identity; cleanup effects on that same target remain ordinary observable mutations.
- No cleanup, return, or endturn implicitly publishes unrelated local variables into source graph fields.

Use the existing `finally` construction and logging fixture; this is a control contract, not a proposal for extra exception syntax.

<a id="messages"></a>
## M. Message isolation and real integration boundaries

These cases are protocol harnesses. They provide small deterministic scenarios without inventing a new spelling for transport setup that is not fixed by the current documentation packet.

### M01 — A complete update is one owner operation

**Sources:** [SEM] §§24–25; [CORE] §7.

An owner starts with `total = 0`. Two senders submit complete `add(4)` and `add(9)` operations. Deliver both in either admitted order.

**Expected:** `total = 13` in both orders, each operation executed once, no simultaneous active turns in that owner. Distinct owners may run concurrently. No L3 lock is added to the counter code.

**Counterexample test:** two split clients each read `10`, compute `11`, and then send a write. A final `11` is allowed by that split protocol. Serial execution alone must not be advertised as an atomic read-modify-write spanning separate messages.

### M02 — Fan-out multiplies deliveries, not source executions

**Sources:** [SEM] §28; [GUIDE] “post: one call, multiple deliveries”.

Prepare two independent asks, each with three answer destinations. Each source call increments its own execution counter and returns a distinguishable value.

**Expected:** two source executions, two original results, six answer deliveries. Bind all answer routes before publishing requests. One failed answer delivery does not reclassify its already completed source call as an undelivered request. A no-result source call creates neither a synthetic result nor an automatic application ACK.

### M03 — Stored arguments and the dispatch clock

**Sources:** [SEM] §28, “Events and time”.

Form an argument with a side effect, prepare a request, change the source variable, and then dispatch. Delay dispatch deliberately before starting an explicit timeout.

**Expected:** argument side effect exactly once; `undelivered`/`unanswered` receive the stored formed arguments, not a reevaluation after the variable changed. Timeout is measured from actual sending. Expiry alone does not cancel execution or automatically discard a later reply. Use a controlled clock in the harness and assert the threshold rule; do not demand an exact wall-clock scheduler delay.

### M04 — Copy, reference passing, and storage transfer stay distinguishable

**Sources:** [SEM] §§20, 22, 24–26; [L2] §§8, 13, 15.

Test the same small graph under three operations:

| Operation | Identity and ownership observation |
|---|---|
| ordinary reference passing within one owner | same graph; same structural parent |
| `(copy(@Template))` or a new executing Message from an explicitly supplied template | new slot sequence with stored addresses retained; a new Message uses its separate construction/ownership contract |
| supported transfer of a non-executing letter's storage | storage/addresses preserved; one owner after transfer; structural parent unchanged |

Retain a result reference across an ordinary function return and confirm it stays reachable without an implicit return-time copy. After all ordinary roots are released, test collection at the specified end-of-turn boundary. Do not infer lifetime of an escaped pointer to a completed native activation from graph reachability.

<a id="author-question"></a>
## Q01. Current admission and test phases

This retained section ID now records the current phase contract. The older corpus's automatic-scheduling question cited a superseded document snapshot; the supplied `docs/` edition separates the stages. See [normative admission](../LMX_semantics.en.md#admission), [test receiver](../LMX_semantics.en.md#test-receiver-contract) and [explicit compilation](../LMX_semantics.en.md#explicit-compilation).

| Stage or event | Contract to observe |
|---|---|
| Structural graph construction | Written DATA is preserved; candidate bodies, computed defaults and `test` do not execute merely by being present |
| Compiling a reached call | Used interfaces and primitive compatibility are checked; the result is cached |
| Build-test phase after L1/C generation and before machine compilation | The interpreter executes the build's reached tests; their results enter the `satisfies` cache, and a failed test prevents acceptance/compilation |
| DATA namespace preparation | Root declarations and required stream receivers are interpreted; an arbitrary nested `test` record is not executed merely because it exists |
| Compiled L2 execution | No automatic `satisfies` call; explicit user-code calls execute normally |
| Native L3 execution | Maximal checks at reached operations, reusing applicable cached results |
| Reached interpreted operation | Standard `satisfies` checks used fields at every nesting level explicitly accessed by Consumer |
| Uncached `satisfies` with `test` | After interface checking, the receiving expression's specified checkers execute; the first `0` stops the sequence, and the result is cached |
| Calls made by a checker | Ordinary native/walker dispatch; no hidden forced-walker mode, rollback or mock candidate |

V05 instruments these distinct events rather than assigning one global count to every possible use of a candidate. A build stage and a later dynamic reception are separate events; a native dispatch by itself is not an instruction to rerun every test in the graph. Explicit checker programs V01–V04 retain their concrete expected results.

## Documentation reconciliation applied in this revision

| Earlier corpus form or claim | Current contract used here |
|---|---|
| `reference/` document paths and old exported-file line numbers | Bundled `docs/` paths; stable sections/anchors |
| Single-source `merge(Source)` intended to make one object | `(copy(@Source))` |
| Multi-source `merge(Model Values)` intended as one reference or returned Structure | `(merge(@Model @Values))` |
| DATA placement gives import/copy/merge DATA arguments | All three consume sources under their contract; expression grouping preserves each array boundary in every placement |
| Copying or merging directly overwrites the receiving source graph | The receiver remains written; its result stream is consumed through namespace |
| Separate streams overlay the destination using merge's model-slot rule | Only one merge's explicit sources participate in its overlay; normal DATA repetition governs separate streams |
| Inline-local initialization left as an open choice or based on old answer R106 | C-01 explicitly has no available source for missing: ordinary int admission rejects uninit; empty source records do not cancel active lexical bindings |
| Nested/preallocated T storage under uninit, in-place retagging, or a stable raw address after graph initialization | Author clarification: code-only `uninit:T`, zero value payload; local writes stay local, explicit graph assignment replaces the fragment; G13 |
| Old automatic-test scheduling question | Current separated phases, V05 and Q01 |
| Operators require a private registry or a fixed result type | P23 declares the first `lmx` input, the priority separator and a single result of type `T` |
| Grouping a copied stream forces its wrapper to be the source-root copy | The wrapper has new storage slots holding the original target addresses; target parent links and cycles are retained; G04/G13 |

An explicit structural model checks used fields at every nesting level explicitly accessed by Consumer. A named `Name :: DATA` requirement compares ordered input types and the result. Both use the common `satisfies` mechanism, followed by a specified `test`; its result is cached. Compiled L2 runs subsequent `satisfies` only when explicitly called in user code; the interpreter and native L3 perform maximal checks.

## Suggested implementation sequence and evidence

This order groups dependencies; it adds no new project gate and does not require rebuilding everything after a small edit.

1. **Common parse and source preservation:** block boundaries, declaration/call roles, named-actual boundaries, OP17. Keep the written graph while resolving roles later.
2. **Ordinary call, places, and signatures:** B-01–B-13, C-01, T01–T05. Establish that the right place is read and written before using richer scenarios as evidence.
3. **Declaration arguments and import:** D-01–D-04, then P01 and P07. Check counts and visibility, not only final totals.
4. **Expression operations:** OP01–OP16, then P23. Exercise skipped and repeated effects as well as arithmetic.
5. **Graph composition and the complete pattern scenarios:** G01–G13 and P01–P23. Check aliases, retained copies, actual parents, source preservation and zero-payload uninitialized records.
6. **Explicit checker programs:** V01–V04 and T02/T06. Use V05/Q01 to distinguish construction, build-test and reached-admission events.
7. **Backend parity and explicit update lifecycle:** the relevant N/OP18 matrix and generated-code observations; native-local places must preserve language semantics without being treated as arena records.
8. **Codec, Message and integration fixtures:** G10 and M01–M04 on the affected runtime components.

For each executed variant, preserve at least:

| Receipt item | Required content |
|---|---|
| Identity | Case ID, variant, source bytes/hash, repository revision and relevant selected profile |
| Invocation | Actual command/entry, actual arguments, initial graph state |
| Execution | Caller/callee modes; whether the intended body/handler was reached |
| Expected | Return/verdict, effects/counters, identities/write targets, and specified failure phase |
| Actual | Observed counterparts, exact diagnostic if any, relevant trace |
| Result | PASS / FAIL / NOT RUN; use BLOCKED BY REQUIREMENT CONFLICT only for quoted explicit contradictions between current governing requirements |

Use the project's existing L2/L3 runners. For an implementation slice, run its minimal changed case and affected dependencies; choose full self-build and broader suites under [CODING]'s existing conditions. Preserve the difference between a source reviewed here, a program that translates, and a program whose required path actually ran.

Do not weaken a negative control to make the implementation pass. Examples especially worth preserving are the alias-versus-copy distinction in B-03/B-04, named-interface permutation in B-10, the two `scratch` stores in OP08, repeated raw evaluation in OP03, the candidate that reads twice in V02, successful ACK with failed feedback in V04, and a tree wrongly retaining its original mutable leaf in P12.

## Snapshot record

These SHA-256 values identify the bundled normative documents used for this revision. They are provenance, not execution receipts. Companion pattern guides and reports are regenerated in the same archive from their source examples; they do not receive stale hashes copied from an earlier package.

| Bundled source document | SHA-256 |
|---|---|
| [CORE.md](../CORE.md) | `642e0d32fab85dab587f8ac1cfc38ae497e8c3fa96d2f854342afdd49da242b2` |
| [L2_L3_CODING_INSTRUCTION.md](../L2_L3_CODING_INSTRUCTION.md) | `a0633b471a12852b7fc449a5bc19e7fdd39c8db94e57d9a700a021ddb587a185` |
| [L2_spec_en.md](../L2_spec_en.md) | `488d63369ca3d6f0d70e45fc3348bedd616f5dfe1323ad173ce86c2d7e5016d9` |
| [LMX_grammar.en.md](../LMX_grammar.en.md) | `8cbc3f46eb38728ff4c39c71409adf8f134a1cbb88767e1b19190787659d8de5` |
| [LMX_semantics.en.md](../LMX_semantics.en.md) | `f0ca55081d7899d3375f422542d3a8f8628fa6d164a587e21edad1ec549478bc` |
| [LMX_semantics_guide.en.md](../LMX_semantics_guide.en.md) | `8606737f8f2dd7e35ea588fbc88ce4fc6dfc979c593c583be4271d4b971c02a0` |
| [README.md](../README.md) | `4b307dbcd03a615cc2bf1fd7c461cecbc276c8b7d7d318b0d845db1cba8fd136` |
| [REVIEW_NOTES.md](../REVIEW_NOTES.md) | `0d4490dec511eed2d1077d602b2b45de65a245df37126c2b125101a3665bb454` |
| [implementation-notes.en.md](../implementation-notes.en.md) | `f0f83488f6cb808a9db08766297e2f03607e296f88a0c4f4785d5ce053b7bbcc` |
| [kernel-implementation.en.md](../kernel-implementation.en.md) | `8d6b89d8270d04d143ca78bf5062f50f51140e2d20fc88492a5f8a802f0367af` |
| [source-comparison.en.md](../source-comparison.en.md) | `c33d38ffdb938e2b01e4e86c8a59be3638a056fc7422afbdb93f328e7f728053` |

<!-- Relative source links for the package layout. -->
[P1]: LMX_Design_Patterns.en.md
[DP1]: LMX_Design_Patterns.en.md
[P2]: LMX_Design_Patterns10-18.en.md
[DP2]: LMX_Design_Patterns10-18.en.md
[P3]: LMX_Design_Patterns19-23.en.md
[DP3]: LMX_Design_Patterns19-23.en.md
[S]: ../LMX_semantics.en.md
[SEM]: ../LMX_semantics.en.md
[G]: ../LMX_grammar.en.md
[GRAMMAR]: ../LMX_grammar.en.md
[L2]: ../L2_spec_en.md
[GUIDE]: ../LMX_semantics_guide.en.md
[CORE]: ../CORE.md
[CODING]: ../L2_L3_CODING_INSTRUCTION.md
[UNINIT]: ../LMX_semantics.en.md#uninit-zero-payload
