# Array expressions, operation depth and indexed operations

**Array assignment and declaration, 2 December 2026.** An Array declaration creates its own instance descriptor in `value`; there is no `uninit:Array`. `A := B` copies admitted elements into A's existing `storage`. It preserves A's descriptor, `parent`, TypeRef, `length`, storage address and reserve; it neither aliases B nor silently resizes A. Shape/admission checks and the required RHS snapshot precede stores. An explicit allowed resize of a dynamic Array is a separate operation. References are passed as pointers.

If every axis length is specified at creation, storage for the complete fixed extent is allocated immediately; the Array has no capacity and never changes size. A zero extent is still specified. Any unspecified axis makes the Array dynamic; its reserve is proportional to the explicitly specified axes under the allocation policy. Initializer length and `capacity == length` do not turn a dynamic Array into a fixed one. Creating an Array does not promise zero values for unspecified primitive elements.

Every Array TYPE occurrence, including the target type in `@[]T`, obtains the shared canonical type descriptor. Constructing a typed pointer TYPE also obtains its canonical descriptor and retains the target TypeRef. The `type` field has an actual target; this is not deferred until an Array instance exists. A pointer declaration alone does not create that target instance. The shared TYPE descriptor and the instance descriptor in `value` are distinct. [Declaration](ARRAY_STORAGE.en.md#array-declaration) · [Fixed and dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic) · [TYPE materialization](ARRAY_STORAGE.en.md#type-materialization).

`lmx` is the distinct **lmx-link** type: a reference to the existing Array that represents an LMX Structure, not that Array value or an ordinary pointer type. A bare Structure mention is such a link. `@link` yields an ordinary pointer directly to the target Structure, not the address of the link record and not a double pointer. The link and that pointer have the same `value` — the target Structure address — but different types and translation rules. A reached nonoperator lmx-link expands in expressions and actual sequences, including a computed link; `@link` passes the Structure whole. [lmx-link](LMX_semantics.en.md#lmx-link).

Ordinary pointers transparently support target field access, indexing, calls and the applicable target-assignment operations. Assigning an address to a pointer uses the existing conversion table and `satisfies` on that address. A numeric RHS is an address candidate: zero passes the same check, bare `@` admits every numeric address, and `@int: p; p := 16384` checks address 16384 for `@int` rather than rejecting its numeric spelling or writing 16384 into the target int. Addresses are stable and the TypeRef before `value` supplies the addressed value’s type. A pointer-valued RHS retains its TYPE. Failed address admission does not trigger a second interpretation as target assignment. When the target-assignment contract consumes an Array value through a pointer to Array, it copies elements into the existing target storage without replacing the descriptor. Bare lmx-link follows its distinct expansion rule; `@link` supplies the target pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

This chapter is the Array-facing entry to the complete normative [tensor specification](TENSOR_EXPRESSIONS.md). Written operator bodies follow the [bracket subparser](BRACKET_SUBPARSER.en.md); ordinary expressions, names, roles and live graph traversal retain their common rules. These are documentation and implementation contracts, not a claim that production parsing or execution has passed.

## 1. Values, types and selection

`lmx` is the lmx-link reference type targeting an existing LMX Structure. The target Array storage holds addresses
of graph-record values. `[]@` is an ordinary Array of raw void pointers; `[]int`
stores int values directly, and `[]lmx` stores lmx-link values. These contracts
must not be conflated. Array operations use the actual admitted element type;
a method that cannot consume an element diagnoses that application. Text remains
an Array with its declared character element type.

In an Expression or argument sequence, a nonoperator `lmx` is expanded at its
current position and processing resumes at its first inserted occurrence.
The rule applies equally to a computed `lmx` result. Explicit `@link` instead supplies an ordinary pointer whose value is the same target Structure address; it does not expand or introduce another pointer level. An ordinary Array or an
anonymous grouping region does not acquire this behavior merely from its graph
representation. A whole Structure is passed explicitly as `@Struct`. Grouping
selects occurrences without executing them; each operation obtains values,
places or unevaluated expressions according to its own contract.

The existing Array object retains `parent/length/storage`; a `lmx` value stores
the address of that object as a link value, with no duplicated header. TypeRef points directly to a canonical immutable type description. The complete normalized left declaration determines that type: `[2][3]int` retains shape `(2,3)`, whereas `[][]int` retains two unspecified extents. Initializer rows validate rectangularity and flatten data without silently specializing `[][]int`. An operation obtains dimensions from the actual type, uniquely derivable information and its available instance access context; missing required dimensions cause a diagnostic. Flat operations remain valid when they do not need those dimensions.

The instance descriptor itself is in the Array's value. The system parent can provide the instance access/lifetime context, including a View's source and access map when needed. That context is constructed with ordinary Structure templates and deep merge; copy only transfers ready field addresses and shares their targets. No extra LMX header field or second type system is introduced. For a dynamic Array, equality of length and capacity removes the need for extra reserve information; a fixed Array has no capacity; it does not forbid a parent context needed for lifetime or access. [Storage](ARRAY_STORAGE.en.md) distinguishes type, capacity and instance context.

Stored references and ordinary graph identity are preserved. `struct[i]\[j]` is ordinary indexed path traversal, not evidence of another flat axis. A Structure containing Arrays can be consumed by methods that accept those values, but a rectangular tensor extent is not inferred from arbitrary nested fields or the first element.

A result is assembled under its complete declared/evaluated requirement. A dense result with persistent output extents must retain those extents through that requirement or an explicitly defined access context. Variable-shaped results may be ordinary Structures. Empty results use the declared result contract; the implementation does not invoke a made-up first cell to guess a type.

## 2. Ordinary operations are elementwise

| Ordinary form | Array contract |
| --- | --- |
| `A + B`, `A - B`, `-A` | Corresponding scalar arithmetic at every admitted cell |
| `A * B` | Component multiplication; never an implicit dot or matrix product |
| `A / B`, `A % B`, `A ** B` | Corresponding scalar operation with its actual types and domain |
| `A = B`, `A != B`, ordering comparisons | Component predicates and their declared result type |
| Bitwise, shift and logical methods | Their admitted component contracts, preserving demand and roles |
| `A := B` | Ordinary pointwise assignment to real places |
| `slice .: source` | Dedicated slice assignment with explicit RHS broadcasting |

Iterated Array shapes/frames match exactly. Scalars contribute no axes and can be supplied to each application when the selected method admits them. An Array of length one is still an Array and does not silently stretch to another extent. Scalar division, overflow, result admission, comparison and short-circuit contracts are not replaced by generic machine-double arithmetic.

```lmx
[2][2]int: A [1 2; 3 4]
[2][2]int: B [5 6; 7 8]
@: components A * B
# [5 12; 21 32]
@: matrices A [*] B
# [19 22; 43 50]
@: mask A > 2
# [0 0; 1 1]
```

`=` is equality, `^` is XOR, and `**` is power. Power has `sys\priority("**") = 131` and derived RHS minimum `131`: `A ** B ** C` groups as `A ** (B ** C)`. The same grouping policy applies to `.(depth)**` and `[**]`, subject to each method's type and shape admission. `**=` retains assignment priority. [Numeric derivation](EXPRESSION_ALGORITHM.md#power-priority). No general `.op`, `..op` or `...op` aliases remain. Quoted receiver names retain their exact spelling; there is no parallel family of dotted callable names.

<a id="inline"></a>
### 2.1. Inline Array values

In VALUE position `[items]` constructs one anonymous Array through common P0.
Its element type and storage follow its ordinary constructor contract. The
brackets do not assign type `lmx` or identify every Array with `[]@`. Elements
are obtained in ordinary demand order; the first element is not trial-executed
to choose a type. A typed constructor such as `[]int: [10 20]` uses the declared
element requirement directly. Empty and singleton Arrays remain Array values;
there is no special sole-argument or sole-Structure expansion rule.

```lmx
int: a 1
int: b 2
int: d 4
@: result a + b + [10 20] + d
# [17 27], with grouping ((a + b) + [10 20]) + d.

@: arr0 [1 2]
@: arr1 [10 20]
@: arr2 [100 200]
@: totals arr0 + arr1 + arr2
# [111 222]
```

`[arr2]` contains one whole arr2 reference. It does not flatten or copy arr2, request broadcasting, or add a dimensional claim to its element. An operation consuming it receives the actual element under its own contract. A typed rectangle `[2][2]int: [1 2; 3 4]` instead constructs one flat backing and validates equal row lengths. Both `[1 2; 3 4]` and `[[1 2] [3 4]]` are admitted row forms in that typed constructor.

Construction or intermediate storage may be removed only when identity, lifetime, scalar types, demand and failure order remain unchanged. Merely seeing an inline Array does not authorize reassociation, FMA or eager execution of later occurrences.

<a id="depth"></a>
<a id="dotted"></a>
## 3. Depth and held actuals

`.(expression)op` supplies **depth of one external traversal**. Positive d visits d outer logical axes; explicit zero means maximum depth. For an Array of rank K, d>0 requires d≤K and leaves K−d axes in each cell. Depth zero reaches scalar elements of that Array. Original scalar or explicitly held actuals do not acquire axes. The number is not cell rank and is not a reduction-axis selector.

A custom operand receives the declared int depth and may define its own meaning. Standard Map restrictions, including nonnegativity and depth>K, apply only when that profile is selected, not globally to every method.

Absent depth remains absent and selects the method's default. Ordinary arithmetic defaults to maximum pointwise application. A whole matrix method without a modifier gets its whole inputs; explicit zero instead requests maximum depth. The two cases must not be globally conflated.

```lmx
@: cells A .(0)* B
# [5 12; 21 32]
@: explicitCells A .(2)* B
# [5 12; 21 32]
@: rowDots A .(1)[*] B
# [17 53]
@: wholeProduct A [*] B
# [19 22; 43 50]
```

These examples use the rank-two A and B above. After selecting cells, the wrapper calls the **base handler without re-entering automatic Map**. `A .(1)* B` therefore does not silently map the row inputs again or reinterpret them as dot products: a scalar base `*` diagnoses them unless it has a separately admitted whole-cell contract. `A .(3)* B` fails because three outer axes do not exist. `A .(0)[*] B` likewise needs a base-product contract accepting scalar cells; absence of the modifier is the normal whole-product form.

The explicit depth expression is obtained once on demand in its original
context, not during grouping or priority calculation. Operator transport is
infix `(left, depth, right)`, prefix `(depth, right)`, or suffix `(left, depth)`.
The bilateral template is checked before either unilateral template. `right`
is one argument, possibly an operator-free group or an Array. Missing sides
remain absent; a method establishes its own admitted forms.

`$x` or `$(expression)` holds an actual whole for the current traversal, obtaining it once without copying. For Z `(rows,cols)` and bias `(cols)`, `Z .(1)rowAdd $bias` passes a row and the whole bias. A declared rowAdd can explicitly write ordinary `+` in its body; the wrapper does not introduce that second Map automatically. With depth 0 it passes one Z element and the whole bias, never hidden bias[j].

Frames of iterated Arrays agree exactly. Zero frame extents call no kernels. An empty frame tuple means one call. DATA, TYPE, RAW, NAME, PLACE and void consumers retain their declared roles. Internal axis rules of `.(d)[op ...]` address the remaining cell. See [operation depth](OPERATOR_DEPTH.en.md) for the complete contract.

## 4. General indexed operations and matrix contracts

`[op rules]` belongs to one common family. Its ordinary LMX configuration selects the scalar/cell kernel, optional reducer, initial state, result builder and numeric/access policies. These are structures and callable references, not a new options registry or an implicit implementation of algorithms.

| Rule | Meaning |
| --- | --- |
| `i:j` | Equal input coordinates, reduced together; equal extents required |
| `i=j` | Shared retained coordinate; equal extents, no singleton expansion |
| `i*j` | Independent coordinates merged into extent `dim(A,i)*dim(B,j)` |
| Unmentioned axis | Free independent output axis |
| `-> positions` | Permutation of the canonical output-axis list |

An input axis appears in at most one relation. Canonical output order is retained `=` axes in rule order, composite `*` axes in rule order, free A axes, then free B axes. Every output position appears exactly once in a permutation. Explicit rules disable automatic batch inference. Options alone do not create a rule list.

```lmx
@: matrix A [*] B
@: outer A [* ()] B
@: sums A [+ ()] B
@: shortest A [+ 1:0; reduce := min] B
# [6 7; 8 9]
```

Absent rules select the named method's default; present empty rules select no links. Therefore `A [*] B` is automatic matrix multiplication and `A [* ()] B` is an outer product. `A [+ ()] B` combines all independent pairs by addition. Binary contraction uses a separately chosen reducer; `+` alone does not mean min-plus. With no reduced axes, default reducer/state configuration is unused and no identity is requested; an explicitly supplied inappropriate reduce actual is diagnosed.

Unary arithmetic is distinct from the geometry-only `[*]` forms:

```lmx
[2][3]int: M [1 2 3; 4 5 6]
@: rowSums [+ 1:] M
# [6 15]
@: rowProducts [* 1:] M
# [6 120]
@: traceValue [+ 0:1] A
# 5
@: diagonalProduct [* 0:1] A
# 4
@: diagonal [* 0=1] A
# [1 4]
@: transposed [* -> 1, 0] M
# [1 4; 2 5; 3 6]
```

The numeric contracts preserve separate kernel output, accumulator state and final result types. Identity is a neutral of the state algebra; an arbitrary seed is not renamed identity. A first-item reduction needs its admitted conversion into state. Each mutable accumulator is independent. Empty identity or seed results pass through the selected finish method. Min/max retain the first selected typed record on ties. Parallelization needs actual algebraic and numerical permission, including overflow, NaN, signed zero and rounding policies.

### 4.1. Whole matrix operations

| Operation | Whole-object contract |
| --- | --- |
| `[+]`, `[-]` | Matrix addition/subtraction; unary `[-]` gives the opposite matrix |
| `[*]` | Automatic vector/matrix product or explicit indexed contraction |
| `[\]` | Left solve `A X = B` |
| `[/]` | Right solve `X B = A` |
| `[**]` | Integer matrix power under its numerical contract |
| `[=]`, `[!=]` | One whole-matrix equality/inequality result |
| `inv`, `transpose`, `adjoint` | Inverse, transpose, conjugate transpose |
| `det`, `slogdet`, `trace`, `rank`, `norm`, `cond` | Whole-object characteristics with declared conventions |
| `lu`, `qr`, `cholesky`, `eig`, `svd`, `schur` | Structured factorizations and spectral results |
| `pinv`, `nullspace`, `leastSquares`, `kron` | Explicit generalized inverse, kernel basis, least squares and Kronecker product |
| `math\linear\exp`, `log`, `sqrt`, `sin`, `cos` | Matrix functions in the stated namespace |

No inverse is inferred from scalar `/`, `~` or `!`. Solve is not an indexed reduction of scalar divisions. Real/complex domains, rectangular or singular inputs, tolerance, empty shapes, branches, mutation and failure contracts are specified individually in [the full matrix chapter](TENSOR_EXPRESSIONS.md#matrix-contracts). The complete 529-entry operation catalogue is in the same normative document; catalogued or future-imported capability does not imply a completed implementation.

### 4.2. Shape and numerical admission

Automatic `[*]` contracts the last axis of A with the penultimate axis of B. Earlier batch shapes match exactly; absent or singleton batch axes do not broadcast. A vector is temporarily a row on the left or a column on the right, and only those temporary axes are removed. Explicit index rules select a different coordinate plan and disable automatic batch inference. Complex multiplication never adds conjugation; use the declared scalar conjugation or `adjoint` explicitly.

Left solve accepts a square nonsingular coefficient matrix with RHS `(n,k)` or a column-vector `(n)` and retains that RHS shape. Right solve satisfies `X B=A`; its vector actual has row meaning. Rectangular or singular problems use separately declared `leastSquares` or `pinv`, not a silent fallback. Integer inputs require an appropriate declared result type; solve never substitutes truncated integer division.

Initial approximate solvers, factorizations, spectral/SVD methods and matrix functions require finite inputs before a reached backend call. This is not a ban on IEEE NaN/infinities in pointwise arithmetic, indexed products or geometry; exact algebra keeps its own domain. The SVD cutoff `atol+rtol*σmax` uses a declared comparison type and checked arithmetic. Overflow to infinity or NaN cannot silently produce rank zero. Empty singular-value lists do not require a maximum. Full rules are in the [numerical contract](TENSOR_EXPRESSIONS.md#matrix-numeric-contract).

The strict indexed profile preserves reduction order, intermediate types, rounding and permitted demand. A GEMM name or matching matrix formula does not prove those properties. A backend must preserve them, or be selected under an explicit numerical profile permitting its reassociation/FMA/precision and publishing the scope of its reproducibility. Whole numerical algorithms retain their own declared residual/accuracy contract.

[slogdet](TENSOR_EXPRESSIONS.md#matrix-slogdet-contract) returns ordinary `sign` and `logAbsDet` fields without first forming a potentially overflowing determinant. Singular input yields `(0,-∞)` in a supporting profile; `0×0` yields `(1,0)`. A [factorization result](TENSOR_EXPRESSIONS.md#matrix-factor-reuse) can expose an ordinary solve method over its retained factors, so repeated RHS do not repeat factorization. These profiles add no mandatory Array fields or new square-operator names.

The actual shared LMX [matrix-power body](patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx) handles the minimum signed exponent without taking its absolute value and preserves the specified multiplication order. [Backend admission](../core_catalog/matrix/README.ru.md) separately records native layout, rank, status and transpose/adjoint restrictions. Source code and declared contracts do not imply completed production execution.

Matrix preparation reuses the source Array's actual shared TYPE through the [descriptor receiver drafts](../core_catalog/types/array_descriptors/README.ru.md); an ordinary pointer first resolves its target TYPE. `Tensor.array` holds that source and optional `Tensor.access` holds a derived mapping. Declared axes are not copied into a permanent per-Tensor shape header. [Narrow extension drafts](../core_catalog/matrix/EXTENSIONS_DRAFT.ru.md) describe complex-float Gram, diagonal-regularized least squares, real symmetric tridiagonalization and eigenvalues-only composition from the bundled APIs. They also record the actual NNabla kernel limitations. These are adapter contracts and source links, with production LMX execution still `NOT_RUN`.

<a id="assignment"></a>
## 5. Assignment, slices and overlap

`destination := source` retains ordinary pointwise assignment. The destination is resolved once. Array shapes match exactly; an admitted scalar may fill its selected places. RHS values and all target admissions are established before stores. A group of places is not copied into unrelated variables:

```lmx
int: a 1
int: b 2
int: c 3
(a b c) := (b c a)
# a=2, b=3, c=1
```

`(a b c) := copy(@d)` uses the group/field-stream consumer when d names the
source Structure; the explicit pointer preserves d as the copy input. Copy
moves stored addresses, without cloning their records. Any result whose type
is `lmx` resumes the common expansion mechanism at its current position. No
special single-argument or single-Structure rule is added. A ready Array destination retains its count, shape and identity. A declared reference PLACE keeps its separate ordinary reference-assignment admission; real row/plane regions do not have fictitious pointer slots to rebind.

`slice .: source` broadcasts the RHS to the already selected destination shape. Align source axes to the right, pad missing leading axes with one, and require each source extent to equal its target extent or be one. Extent 1 may expand to zero; extent zero cannot expand to a positive length. The destination is not resized.

```lmx
[2][3]int: matrix [0 0 0; 0 0 0]
[3]int: row [10 20 30]
[2][1]int: column [100; 200]

matrix[:][:] .: row
# [10 20 30; 10 20 30]
matrix[:][:] .: column
# [100 100 100; 200 200 200]
```

`matrix[:][:] := row` is a shape error. `matrix[:][:] .: [1 2]` is a broadcast error. A flat `matrix[:]` has one selected axis; chained `matrix[:][:]` retains two selected axes. The PLACE slice's shape, not its punctuation alone, determines broadcasting.

### Depth on slice assignment

`.(N).:` keeps the name **depth**; rank is the number of axes in the resulting target slice. For `(2,3,4)`, positive depth 1 selects `(3,4)`, depth 2 selects `(4)`, and zero means maximum and individual places. Its PLACE profile first prepares one RHS broadcast map to the **complete original target shape**. Depth then controls traversal granularity over those prepared places. It does not run generic exact-frame VALUE Map on raw RHS shapes. Thus RHS `(4)` is admitted for `(2,3,4)` at depth 0, 1 or 2; shape admission and the assignment map are unchanged. Prepared scalar places at depth zero are not rejected as non-slices. No extra ban on broadcasting inside a cell is introduced. All needed RHS values across the entire frame are retained before the first store.

Both assignment contracts share preparation, snapshot, admission and store. Overlap uses pre-write RHS values; broadcasting need not materialize a repeated destination-sized RHS. Duplicate physical target addresses require an explicitly supported deterministic scatter/reduce rule, otherwise they are rejected. Compound updates resolve the target once, compute with the corresponding base operation, then reuse this writer. Prefix/suffix updates keep their ordinary result identity and pre-update snapshot rules.

A VALUE slice retains its ordinary fresh-selection contract unless a View is explicitly selected. A PLACE slice supplies actual cells for this operation. Range resizing remains the separate replace/splice contract. Negative direct Array indexes remain invalid; use pointer arithmetic for a valid relative-address task. [Slices and ternary](TERNARY_AND_SLICES.en.md) define defaults and checked/native boundaries.

## 6. Minimal fusion and implementation boundary

```lmx
@: scores fuse(2 * left + right * right)
@: mask scores >= limit
return: compress(scores; mask)
```

`fuse` consumes RAW Expression. Its initial guarantee covers Scalar and Map→Map with a fresh final result and no materialized intermediate Array results. Supported input access maps, actual types, numerical boundaries, demand and observable failure order are preserved. Matrix products, reductions, arbitrary callbacks, streaming stores and all View maps are not automatically admitted.

`destination := fuse(expression)` and `slice .: fuse(expression)` first obtain the final fresh result, then perform ordinary assignment. A late arithmetic failure cannot silently leave a prefix written merely because fuse appears on the RHS. [Fusion](FUSION.en.md) defines the exact minimum and unsupported-plan diagnostics.

<a id="implementation"></a>
Preparation uses the statically available method, role, type, dimension and
access information. If demanded execution produces a `lmx`, processing resumes
with its type-driven expansion; a complete final sequence need not be known
before all execution. Ordinary Structures/templates and copy/merge carry
settings and parent context. The executor consumes them without an expanded
program clone, alternate namespace, eager evaluation of unused arguments or
replaying a completed producer. Call arguments fill the already defined DATA
places; alternative readings are not used to choose another same-named method.

Malformed depth, unavailable required dimensions, incompatible shapes, invalid axis rules and unsupported plans are translator diagnostics when known, otherwise interpreter diagnostics at the reached operation. User expressions, scalar methods and external library failures retain their existing throws contracts. Error lists are copied from actual base methods, not fictitious dotted aliases.

The [host contract model](tools/array_expression_reference.py) and [tests](tools/test_array_expression_reference.py) check selected contracts; they are not a production LMX implementation. Parser, translator and runtime acceptance remains **NOT_RUN** until exercised by project tools. Numeric acceleration or imported library support must preserve the complete selected contract.
