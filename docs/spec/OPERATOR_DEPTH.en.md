# How operation depth controls array traversal

Imagine a table of numbers. A method can receive a whole row or a single number. The modifier `.(d)` before an operation sets the **traversal depth**, the number of outer array axes to traverse before handing data to the method.

For a matrix `d = 1` gives rows and `d = 2` gives numbers. **Zero means full traversal.** An array’s rank counts all its axes. See [depth and matrix rank](TENSOR_EXPRESSIONS.md#operator-depth) for the distinction.

<a id="syntax"></a>
## 1. Syntax and default

| Form | Meaning |
| --- | --- |
| `A + B` | Ordinary arithmetic default: maximum elementwise traversal |
| `A .(0)+ B` | Explicit maximum depth |
| `A .(1)op B` | Traverse one outer axis, pass the remaining cells to op's base handler |
| `A .(d)op B` | Obtain one nonnegative integer from the ordinary expression d |
| `.(d) method(A, B)` | The call's own named argument: `method(A, B, depth := d)` |
| `A [*] B` | The whole/indexed product contract, without an external modifier |

There are no general `.op`, `..op` or `...op` abbreviations. `.:` is a dedicated slice-broadcast assignment, not depth-one `:=`; `.(d):` is not an assignment alias. Suffix `method.(d)(...)` is not introduced.

A dot immediately followed by `(` starts this modifier rather than a decimal fraction. Inner expressions use the common parser and retain source context. Strings, comments and quoted exact names retain shielding. Written boundaries are specified in the [bracket contract](BRACKET_SUBPARSER.en.md).

<a id="abi"></a>
## 2. Presence and common transport

The service parameter has the declared type int. The traversal rules in this chapter belong to **standard Map profiles**. A custom handler may interpret depth differently; unless it selects that Map profile, nonnegative-depth, depth>K and frame checks are not imposed globally. In particular an admitted negative int can be passed to such a custom method. This does not authorize an arbitrary non-int service argument.

User unary and binary forms are explicitly registered in `sys.operators`. Registration specifies the side of unary attachment; a binary form receives one operand on each side. Method authors choose argument names and types. User operations have the highest expression-operator priority. A generic contract obtains `T` automatically in ordinary calls as well. Explicit depth is passed as named `depth := value`; without a modifier the argument is not added.

For `a .(n)op b` the order is `someLmx`, `a`, `b`, `depth := n`. Only an explicit modifier supplies the final named argument. A declared but omitted side receives `nil` afresh and remains unsupplied for `required`. A prefix use binds its operand on the right. A supplied numeric zero has its own record.

An explicitly written depth expression is obtained once when demanded in its source context. The method can independently use dynamic data to choose its own default. For ordinary arithmetic the default is maximum elementwise traversal. For a whole `[op]`, reducer or DATA/TYPE/RAW consumer, absence retains that receiver's default. **Absence and explicit zero therefore remain distinct:** `A [*] B` receives whole matrices; `A .(0)[*] B` selects scalar cells and needs an actual base-product contract admitting them, otherwise it diagnoses the application.

The method below requires the right operand and depth. Each use returns 2.

```lmx
DepthProbe:
    T :lmx
    T: left right
    depth :int
    required: left right depth
    return: int
    apply:
        return: depth

int:
    x := 10
    both := x .(1 + 1)DepthProbe\apply 20
    direct := DepthProbe\apply(x, 20, depth := 2)
```

The service actual is 2. Original scalars have no missing Array axes to diagnose. This custom method reads the actual under its declared role; not every custom operand is forced into eager VALUE mapping.

<a id="receiver"></a>
## 3. Receiver form and exact names

```lmx
@:
    values := `*`(A, B, depth := 0)
    rowProducts := `[*]`(A, B, depth := 1)
```

The built-in receiver uses its exact name and ordinary logical inputs. The second example supplies corresponding rows of rank-two A and B. A direct call of the custom `DepthProbe\apply` method passes its type first and its named depth last.

Backticks retain exact identifiers. Decoration does not become part of a standard callable name, nor does quoting decode a name. There are no historical dotted aliases. Errors are copied from the actual selected base methods. A wrapper's service depth and an unrelated function's own argument have different owners; no blanket interception of every argument named depth is introduced.

<a id="evaluation"></a>
## 4. One traversal, then the selected base handler

For an iterated Array of rank K, positive d requires d≤K. The first d axes form the frame and the last K−d axes form each cell. Explicit zero selects all K axes. Unlike the former cell-rank proposal, d>K is an error, not clipping.

| Shape | depth | Cell | Frame |
| --- | ---: | --- | --- |
| `(2,3,4)` | 0 (maximum) | One element | `(2,3,4)` |
| `(2,3,4)` | 1 | `(3,4)` | `(2)` |
| `(2,3,4)` | 2 | `(4)` | `(2,3)` |
| `(2,3,4)` | 3 | One element | `(2,3,4)` |
| `(2,3,4)` | 4 | Diagnostic | — |

After selecting a cell, the common mechanism calls the selected **base handler without re-entering the same automatic Map wrapper**. Otherwise depth would be erased by recursive remapping. Unsupported remaining Array inputs cause an ordinary admission diagnostic; they are not silently descended into. Explicit operations written inside a user's body retain their normal contracts.

```lmx
[2][2]int: A := [1 2; 3 4], B := [5 6; 7 8]
cells :@ (A * B)
# [5 12; 21 32]
sameCells :@ (A .(0)* B)
# [5 12; 21 32]
explicitCells :@ (A .(2)* B)
# [5 12; 21 32]
rows :@ (A .(1)[*] B)
# [17 53]
product :@ (A [*] B)
# [19 22; 43 50]
```

Here `A .(1)* B` does not secretly perform row dots or another automatic scalar Map: the scalar base `*` needs an explicit admission for Array cells, otherwise it diagnoses them. `A .(3)* B` fails because the inputs have only two axes. For a rank-three batch, depth 1 passes matrix cells to a whole matrix method. Axis rules inside `.(d)[op ...]` refer to the remaining cells, not removed frame axes.

Frames of iterated Arrays match exactly. Their cell shapes can differ if the handler admits them. Original scalars contribute no axes and can be repeated. `$x` or `$(expression)` holds an actual whole for this external traversal, obtaining it once on demand without copying. For Z `(rows,cols)` and bias `(cols)`, `Z .(1)rowAdd $bias` passes a row and the whole bias. A declared rowAdd may explicitly use ordinary `+` in its body; the wrapper itself does not add a hidden inner Map. Explicit zero would instead pass each element and the whole bias, never hidden bias[j].

An empty frame tuple means one call. A zero frame extent means no calls. Result requirements and empty assembly are declared rather than guessed by a trial invocation. Required dimensions come from the actual type and valid instance access context. Forgotten initializer rows are not recovered. Cells refer to the same flat backing with temporary parent context; escape requires retained context or materialization.

An Array reached through an explicit pointer participates according to its actual element type. Dense []int stores int directly; []@ stores raw void-pointer values. A value of type lmx is a pointer to an existing LMX Array; @ptr addresses the variable; (@ptr)@ restores its value. In an Expression, a reference to data retains a separate group. @Struct explicitly passes one whole structural address. Links do not invent tensor axes, and struct[i]\[j] keeps its graph-path meaning.

<a id="assignment"></a>
## 5. Special roles and writes

Ordinary `:=` is pointwise with exact Array shapes and admitted scalar fill. `.:` broadcasts RHS to a selected slice. An explicitly supported `.(d):=` selects real places through one external traversal and calls the base PLACE contract; it never turns a row region into a fictitious pointer slot.

The destination is resolved once. All required pre-write RHS values and target admissions are established before stores, including overlapping permutations:

```lmx
int:
    a := 1
    b := 2
    c := 3
(a b c) := (b c a)
```

Ready Array targets retain count, shape and identity. Ordinary declared reference places keep their distinct reference-assignment admission. Compound and attached updates reuse base arithmetic and the common writer. Prefix/postfix names remain `++var`, `var++`, `--var`, `var--`; decoration creates no new exact names. DATA/TYPE/RAW/NAME/PLACE and void consumers keep their declared roles.

Initial fuse computes a fresh final result before outside assignment; it does not silently select streaming writes. Unsupported depth, unknown required axes, incompatible frames or unsupported methods are translator/interpreter diagnostics. Ordinary failures in depth expressions and actual methods retain their throws.

- [Array expressions](ARRAY_EXPRESSIONS.en.md).
- [Minimal fusion](FUSION.en.md).
- [Storage and context](ARRAY_STORAGE.en.md).
- [Operation forms](OPERATION_FORMS.md).
