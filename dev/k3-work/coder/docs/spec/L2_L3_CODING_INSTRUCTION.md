# L2/L3 developer instruction

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

The author's clarification of 2026-12-05 makes `required` demand the corresponding input's explicit actual **on every call**. A default or other declaration data, an initialized retained DATA place, lexical or contextual sourcing, and assignment do not replace supply in the current call. DATA checks this before CODE; reached CODE `required: x` checks the same current call's input-supply fact. An own CODE local receives no input actual: its initializer cannot satisfy `required`. This is not a value-readiness check. Ordinary unmarked inputs keep their optional/default/binding contract; ordinary type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph field and an initialized lexical place in an active frame are distinct. [Full rule and observations](../../html/LMX_semantics.en.md#required-receiver).


**Array assignment and declaration, 2 December 2026.** An Array receives its own instance descriptor in `value` when its place is filled; unused defaults are skipped. There is no `uninit:Array` payload. `A := B` copies admitted elements into A's existing `storage`. It preserves A's descriptor, `parent`, TypeRef, `length`, storage address and reserve; it neither aliases B nor silently resizes A. Shape/admission checks and the required RHS snapshot precede stores. An explicit allowed resize of a dynamic Array is a separate operation. References are passed as pointers.

If every axis length is specified at creation, storage for the complete fixed extent is allocated immediately; the Array has no capacity and never changes size. A zero extent is still specified. Any unspecified axis makes the Array dynamic; its reserve is proportional to the explicitly specified axes under the allocation policy. Initializer length and `capacity == length` do not turn a dynamic Array into a fixed one. Creating an Array does not promise zero values for unspecified primitive elements.

Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it. An Array instance appears under the ordinary rules for filling its declared place. A supplied actual replaces the declaration’s own default; an unused default is not executed. A computed type is evaluated in the current frame before storage for that type is materialized. With no actual, available lexical/contextual source or permitted initializer, required filling fails under the common argument rules; writing an Array type alone does not invent a value. An explicit empty Array is a value. A materialized Array has its own `Lmx(parent/length/storage)` in `value`, not an `uninit:Array` payload. Creating a typed pointer description alone does not create its target Array. [TYPE materialization](ARRAY_STORAGE.en.md#type-materialization).

`lmx` is the distinct **lmx-link** type: a reference to an existing LMX Structure. Copying a link preserves its target without creating another `parent/length/storage` header. Address taking follows one rule: `@link` addresses the variable’s place, just as `@p` addresses any other pointer variable; `@Struct` addresses a directly named Structure. Postfix `@` dereferences, so `@link@` returns the link value. A reached data link retains its target as a group under the common expression rules. `[]lmx` stores links, `[]@` stores raw pointers and `[]int` stores ints directly. [lmx-link](LMX_semantics.en.md#lmx-link).

Ordinary pointers transparently support target field access, indexing, calls and the applicable target-assignment operations. Assigning an address to a pointer uses the existing conversion table and `satisfies` on that address. A numeric RHS is an address candidate: zero passes the same check, bare `@` admits every numeric address, and `p :@int; p := 16384` checks address 16384 for `@int` rather than rejecting its numeric spelling or writing 16384 into the target int. Addresses are stable and the TypeRef before `value` supplies the addressed value’s type. A pointer-valued RHS retains its TYPE. Failed address admission does not trigger a second interpretation as target assignment. When the target-assignment contract consumes an Array value through a pointer to Array, it copies elements into the existing target storage without replacing the descriptor. Bare lmx-link follows its distinct Expression grouping rule; `@link` supplies the address of the link variable’s place; `@Struct` supplies the directly named Structure’s address. [Pointer assignment](../../html/LMX_semantics.en.md#pointer-assignment).

The actual `parent(C)`, including `0`, determines the DATA declarations and argument order. Each invocation owns its formals, CODE locals, control and result, including recursion and calls through references. An explicit actual fills the new formal. For an omitted input the active lexical instance of the same declaration supplies its current value or description, even if the source declaration had no initializer. Otherwise apply the declaration's own data or default, permitted contextual filling and normal uninitialized-state rules. A free lexical name with no declaration in the callee's DATA or CODE denotes its active outer owner's place. A write there is visible immediately. Ordinary frame writes leave the graph unchanged.

Only a declaration operator introduces a variable: `x :int 1` creates the directly named field `x`; `int: a := 1, b := 2` creates a dense `[2]int` group whose fields are reached through `S\int\a` and `S\int\b`. A descriptor variable `T :lmx` permits `arg :T` and grouped `T:` declarations. An ordinary user Structure does not impose its own type on an unknown atom and does not declare variables by that fact alone. The namespace walk still visits declaration groups and modifiers; graph paths preserve the groups that are actually written. Repeated same-level declarations remain separate, and an ambiguous name requires `(i)name`.

`type(x)` returns the declared type from the frame record `{type value}` as an `lmx`. Static primitive, pointer and Array types use shared descriptors; a computed type retains its source expression and obtains a fresh description in the current frame’s local type descriptor. A user Structure is its own type. `type@(p)` follows the entire pointer chain and returns `nil` on a null link. Ordinary generic calls automatically supply the inferred descriptor to `T :lmx`; `arg :T` and `return: T` use that descriptor. `math\(choose(T))\sqrt(x)` computes a pointer to the first admitted direct branch marked by `case`. Structural requirements use `satisfies`; primitives compare their base types. `math\T` is a literal field step. `dispatch(methods, code, args)` selects and calls an implementation and returns its call result.

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

This instruction applies the [semantics](../../html/LMX_semantics.en.md), the
[grammar](../../html/LMX_grammar.en.md), the [L2 contract](L2_spec_en.md) and the
[kernel implementation contract](kernel-implementation.en.md). The author maintains the English documents
under `html/` himself, and `docs/spec` duplicates their information. The
author's requirements and accepted supplements are part of that model: the
[index](README.md#subjects) names the place of each subject in the documents. The architecture of the kernel
is in [CORE.md](CORE.md#kernel-from-scratch). Runtime acceptance requires its own measured evidence; this
document does not report such a run.

<a id="from-c-scheme"></a>
## 0. Writing the new kernel: from the C scheme to LMX

The kernel is written from scratch; its checked self-build sources belong in `src/`
([architecture](CORE.md#kernel-from-scratch)). The former [kernel 2.0](../../lmx-dev/old/kernel-2/README.md) is an archived snapshot; current documentation work follows [the Astra repair map](../../lmx-dev/redesign/astra/README.md). The rules below describe implementation obligations, not a completed migration of the archived source. Its code is not
typed in anew from nothing and is not copied from the former kernel. All the code of the former kernel is carried
over, and while a section is carried it is rewritten by the rules of this section, so that the current semantics
holds in it at once. The rules are the same for every section of code. A case that fits no rule is a question
with a minimal program, not a private form.

The model of the style is the author's adapters: [grouped adapters](../core_catalog/GROUPED_ADAPTERS.en.md),
their sources in [bindings](../core_catalog/bindings/), the current L2 sources of
[tests/l2/current](../../tests/l2/current/README.md), the numeric receivers of
[LMX_Fn_Receivers](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) and the
[pattern comparisons](../../html/patterns.en.md).

### 0.1 The unit of work is a mechanism

- The unit that is carried over is a mechanism with its contract: allocation in the arena, the writer of a leaf,
  the scan of a level, the admission of an actual. It is not a file and not a function.
- Before a mechanism is carried over, its contract is found in the documents and its result is derived from the
  contract. The former code tells how a working algorithm goes; it does not tell what the result must be.
- A carrier of the [ban list](CORE.md#never-in-kernel) is not carried. The code that worked through it is carried
  and rewritten on the mechanism that replaces the carrier ([§0.7](#carrier-replacements)). Nothing is kept
  "for now".
- Where the former kernel wrote one mechanism twice, for its module translator and for the clean graph, one
  implementation is carried, on the clean graph. It takes from the other one what it lacks.
- Every former module has a row in the module ledger of `lmx-dev/`: which component receives each of its
  mechanisms, and what is dropped and why.

<a id="uniform-argument-groups"></a>
### 0.2 Methods are grouped by uniform arguments

In the C scheme every function repeats its own list of parameters, and a call repeats every argument:

```c
double SDL_atan(double x);
double SDL_sqrt(double x);
float  SDL_sqrtf(float x);
```

In LMX the methods whose complete argument and result declarations match share one DATA parent. The declarations
are written once, in that parent. Each method keeps its own body. The author's change of the adapters on
5 December 2026 is this rule ([math.lm2](../core_catalog/bindings/math.lm2), abridged):

```lm2
math:
    sdl:
        case:
            double:
                x:
                    x :double
                    return: double
                    atan:
                        return: c.SDL_atan(x)
                    sqrt:
                        return: c.SDL_sqrt(x)
```

- A group is an ordinary Structure. Its direct DATA declares the inputs and, with `return`, the result. Its
  child Structures with code are the methods.
- The group is named after the data it holds: after the argument types and names, as the `double` branch under `case` and its `x` DATA owner here, or
  after the owner of the data. A group is never named after one of its methods. The names of groups are ordinary
  names of the graph; following a path through them calls nothing.
- A leading `\` selects the lexical scope; graph path steps use adjacent `\`. Bare `up` and
  `node` remain ordinary user names. `length` is a method available everywhere. A field of a C layout record is not such a
  place: it keeps the name of the C field, `length` of the Lmx header included
  ([forms of the first build](#first-build-forms)).
- Types, names, the order of the arguments and the presence and type of the result are kept as they were.
- A method is called by its path: `math.sdl\case\double\x\sqrt(81.0)`. Actuals fill the places of this call in their
  written order; a named actual is written `x := 81.0`.
- An input is not marked `required` merely because it has no default. `required` asks for an explicit actual at
  every call and is written only where the contract needs exactly that
  ([required](../../html/LMX_semantics.en.md#required-receiver)).

<a id="nested-subgroups"></a>
### 0.3 Internal methods are nested subgroups

In the C scheme a helper is a static function that receives again everything the outer function already has.
In LMX an internal method stands in a subgroup inside the group it serves, by the logic of nested procedures in
Pascal. The subgroup declares only what the helper adds. The helper reads the places of the enclosing group
directly, because the frame of that group is active while the helper runs
([DATA frames](../../html/LMX_semantics.en.md#retained-data-frame)).

```c
int        refs_append(Arena *arena, Lmx *refs, void *item);
static int refs_grow(Arena *arena, Lmx *refs, size_t need);    /* used by refs_append only */
```

```lm2
refs:
    arena_refs_item:
        arena :@Arena
        refs :@Lmx
        item :@
        return: int
        append:
            if: room\grow(need := refs\length + 1U) != 0
                return: 1
            refs\storage[refs\length] := item
            refs\length := refs\length + 1U
            return: 0
        room:
            need :size_t
            return: int
            grow:
                if: need <= reserve\of(arena refs)
                    return: 0
                return: reserve\extend(arena refs need)
```

- `append` is a public method: every one of its inputs is a place of its own parent `arena_refs_item`, so a call
  from anywhere can supply them.
- `grow` is an internal method. Its parent `room` declares only `need` and the result. `arena` and `refs` are the
  places of the enclosing active frame: the frame fills every lexically bound declaration, so the helper reads
  the values its caller works with ([filling a place](../../html/LMX_semantics.en.md#binding-autofill)). A call
  from outside that frame cannot supply them as actuals; they would then be filled from their own declarations.
  An internal method is therefore called only from the methods of the group that encloses it.
- The rule repeats at every depth: the helper of a helper is a subgroup of the subgroup.
- The examples of this section and of the next one show the shape of the code. They are not the text of a
  kernel component.
- Methods of one group call each other by short name. A sibling may omit an input and obtain
  the current value from the active declaration in its own formal place.
- A method may call a sibling that is described later: the DATA of the group is complete before its code runs
  ([declaration visibility](../../html/LMX_semantics.en.md#declaration-visibility)).

### 0.4 Own formals and outer places

```lm2
program:
    i :int 5
    f2:
        print: i
    f:
        i += 1
        f2()
```

`program\f(6)` prints 7. The explicit input belongs to `f`. The increment changes its `i`, and `f2()`
receives 7 in its own place. The graph still holds 5 at `program\i`.

```lm2
Box:
    x :int 1
    set:
        x := 10
    nested:
        change:
            x := 10
    run:
        x := 5
        set()
        print: x
        set(7)
        print: x
        nested\change()
        print: x
```

`Box\run()` prints 5, 5, 10. Both calls to `set` write a formal owned by that invocation.
`nested\change` has no `x` of its own and writes the place of `run`. In executable code an explicit
graph path such as `\x` in `run` reaches the source record
([`\`](../../html/LMX_semantics.en.md#node-context)).

A recursive call keeps its own input after a deeper call returns. For a node with directly declared
`left` and `right` fields, a tree traversal can use `item\left` and `item\right` on the same `item`
across recursive calls.
A call used as an actual may enter the same group. Evaluate demanded actuals once. Carry a place
when aliasing or address identity requires it ([kernel contract](kernel-implementation.en.md#interpreter)).

LMX provides storage for returned locals automatically. `return: @x` preserves the selected local place. `return: @(right@ / 2)` evaluates the expression once and returns the address of a typed result record. References in a returned value that reach the same local target must keep that identity after the call. This guarantee covers neither unrelated frame state nor foreign machine addresses.

### 0.5 Public names: signatures and typed references

A component gives its public methods short names at its own level, as the adapters do:

```lm2
        SDL_double_x :: math.sdl\case\double\x
        sqrt :@SDL_double_x @(math.sdl\case\double\x\sqrt)
```

`Name :: DATA` names the signature of a group. A typed reference declares the public name and points at the
method's body. A caller writes `math.sdl\sqrt(81.0)`; the body path `math.sdl\case\double\x\sqrt(81.0)` selects the
same method. The reference keeps the actual parent of the body, so the DATA of the call is still the group
([signatures](../../html/LMX_semantics.en.md#fn-signature)).

The author's documents write these two lines in two ways. The adapters write the path alone, as above. The
semantics and the current L2 tests write the address sign: `SumSignature :: @SumData` and
`sumPtr :@SumSignature @(SumContext\sum)`
([example](../../html/LMX_semantics.en.md#signature-description-consumption)). `src/` uses one spelling
throughout, that of the semantics: `Pair :: @a_b`, `plus :@Pair @(a_b\add)`.

### 0.6 Data is a tree of typed records

- A table of the former kernel that was kept as parallel arrays, as rows of codes or as text printed by the build
  tool is written as records: a named Structure with typed fields in their order.
- The layout of a C record, a constant, a function-pointer type and a prototype are records too, in the order of
  the C layout. The C declarations are printed from them by the receivers of `sys.c\…`
  ([architecture](CORE.md#c-declarations)). A source reads another component's records by path, not through a
  hand-written header.
- A global variable of the former kernel becomes a place of the group that owns the state. The pointer to the
  graph is a local of R0 and reaches the methods as an input of their groups.
- A fixed table size becomes storage that grows from the count.

<a id="carrier-replacements"></a>
### 0.7 What replaces a former carrier

| In the former code | In the new code |
| --- | --- |
| A function with its full parameter list | A method of the group that declares this argument set ([§0.2](#uniform-argument-groups)) |
| A static helper | A method of a nested subgroup ([§0.3](#nested-subgroups)) |
| A type told by the address of a record or by its pool | The TypeRef that stands before the value; ready static types share descriptions; computed types have frame-local descriptions |
| An integer code of a type, a name or an operation | The address of the canonical description or of the canonical string |
| A row of place or name codes beside the graph | The table `{value address → name}` and the Structures of the clean graph |
| A header field for a native implementation or for a reserve | A row of the arena table found by the address of the Structure |
| A second description of the program built for translation | The clean graph itself, read through the common resolver and admission |
| A declaration printed as text by the build tool | A record of the C interface and a receiver of `sys.c\…` |
| A value copied back at return, a dirty mark, a flush | A place of the active frame, written at once |

<a id="form-gate"></a>
### 0.8 The form gate

A file of `src/` is refused when it contains any of the following. The gate is run before every commit into
`src/`; from the stage that has the parser it is run by the kernel itself on the P0 result. Until then the
parse of a file is checked by `check:syntax` of the `lmx-dev` service.

| Refused in `src/` | Written instead |
| --- | --- |
| A definition headed `fn` or `sub`; the call word `fncall`; `call` with three arguments; the path step `data\` as the data of a launch | A method in a group; `C(args)`, `call(@C)`, `call(@A @C)`; an explicit path to the intended Structure |
| A type constructor written after its base; a pointer declared with a separate type word between the name and the value; a cast to such a type | The prefix forms `p :@T value`, `a :[]T`, `@(2)T`, `[]([2 3])T` ([type forms](TYPE_DECLARATION_FORMS.md)) |
| The receiver `private` | Lexical receiving by default; `context` where contextual binding is the contract |
| A `predef:` of a hand-written header; a file `.lm1`, `.c` or `.h` | A record of the C interface; generated L1 and C stay in the repository-root `build/` |
| An identifier of a carrier of the [ban list](CORE.md#never-in-kernel): a classifier of a type by address or pool, a row of name or place codes, a lowering function of a second program model, the former walker | The mechanism that replaces the carrier ([§0.7](#carrier-replacements)) |
| A fixed limit of a table, a depth or a rank | Storage sized from the count |

<a id="first-build-forms"></a>
### 0.9 The forms of the first build

Until the first build is accepted, `src/` uses only the forms that the bootstrap translator knows
([generations](CORE.md#generations)). They are the forms of the model sources named at the top of this section:

- one top-level package Structure per `.lm2` file, with `include:` lines for C headers above it, as the current
  L2 tests write them ([`include`](L2_spec_en.md#lowlevel-abi));
- groups, nested subgroups, methods, `return` in DATA and `return:` in code;
- declarations of primitives, of pointers and of Arrays in the prefix forms, and named records;
- `:=`, the C operators with their C priorities, `=` for equality, `@x`, `\p`, `p\field`, `a[i]`;
- `if:`, `else:`, `while:` and the written boundaries used by the model sources. Indentation determines
  nesting in DATA and CODE; a decrease through any number of levels requires no explicit closing marker.
  A fence of 3–80 dashes retains its structural role. `return` and `end` are ordinary parser nodes:
  `return` acts at its written position and `end` is interpreted by the semantic consumer. Written
  parentheses, blank lines and fences retain their independent structural effects;
- calls by path: positional and named actuals are separated by spaces or commas; `:=` is an ordinary
  operator and `;` retains its structural role ([separators](../../html/LMX_grammar.en.md#separators)); the C door `c.name(args)` only
  inside a reusable LMX method; `sizeof` on an expression or a TYPE; `cast: (T) value` as an ordinary Frame
  ([basic operators](../../html/operators/basic.en.md));
- typed references and `Name :: DATA`.

The draft adds the existing C-declaration receiver pattern to the implemented subset: a `layout:` data
registry consumed by `sys.c\layout`. Field facts generate C declarations, including recursive pointer
fields and alignment wrappers. A layout record is an LMX type, `@Name`; `sizeof(Name)`, `sys.alignof(Name)`
and `sys.offsetof(Name field)` provide physical layout facts. The records move no semantic table out of the
graph.
No authored C header is added to the draft.

Four more forms are listed with their [bootstrap translation](../../lmx-dev/old/bootstrap/README.md):
`sys.c\zero(c.Layout)` (a zeroed local C object),
`sys.c\tls:` (OS-thread-local places read as `c.name`), the doors `c.__atomic_*` with `c.__ATOMIC_*`, and `os:`
with `win:` and `default:` branches ([L2 §20](L2_spec_en.md#lowlevel-abi)); every branch is translated, and the one C
text holds each under its platform's preprocessor condition (`win:` under `#if defined(_WIN32)`, `default:` under
`#else`). A method both branches write is one C name with one signature; a method that the other branch lacks, or
whose signature differs there, is not written yet.

<a id="door-paths"></a>
Use `p\field` to select a field in a native record addressed by an LMX place. The
[record layout](L2_spec_en.md#lowlevel-address) determines how the value is accessed.

A dot inside a word stays in the name when the graph is built. In executable LMX
the compiler rejects a dotted name as a field path. The [doors to C and Python](../../html/LMX_grammar.en.md#foreign)
keep the target name as one atom. Their arguments follow the usual LMX rules.

**A type declared in LMX is named in LMX; `c.` stands only inside reusable LMX methods.** A Structure declared
in LMX, every record of the kernel's layout among them, is a type of the language: a place that holds it is
written `@Name`, never `@c.Name`. `lmx` is the language's Structure type and `@lmx` a pointer to it. A `c.*`
name is never a basic construct of the language: it appears only as the core of a reusable LMX method or
operator, and other code calls that method. The size of a type is the operator `sizeof(T)` with an LMX type,
as in the former code; its core in L2 is C `sizeof`. C library calls, atomic builtins and platform types
live inside such methods. The reason is L3: it has no `c.*`, and it needs the same methods. The author,
7 December 2026: «а скажи какой смысл в бесконечных "@c.*" (к примеру "@c.DeliverServiceFields") если все они и в частности DeliverServiceFields объявлены как lmx структуры? "lmx" в языке это тип (структура lmx) и "@lmx" -- ссылка на него, уберите пожалуста все эти "@c.*" отовсюду где в них нет крайней необходимости» and «Вообще, "c.*" существует _только как ядро какого-то переиспользуемого метода или оператора lmx а не как оснвоная конструкция языка_. Посмотри старый код -- там уже были все эти sizeof в lmx-виде, используйте их также. Причина -- все этим методы нужны в L3 потому что в L3 нет c.*».

**New operators live under `sys.*`.** The first separator after this service root is a dot; later path steps use `\`.
The first dot is syntactically accepted with any identifier root, such as `library.member\child` or
`import: library.*`. A missing or user-defined root is not a lexical error; name resolution determines its meaning.
An operator added for the kernel's needs is a member of `sys.*`, not a new reserved word: `sys.alignof(T)` gives the
alignment of a type, `sys.offsetof(T field)` the offset of a field. Their core in L2 is the C operator; in L3 they
read the TYPE description. `sizeof` stays a bare operator, as in
the former code. The author, 7 December 2026: «Вы можете добавлять любые операторы, кладите их в sys\ и хоть миллион сколько вам надо».
The pass that adds an operator also uses it at every place of the sources that does the same operation by
other means. The runtime is assembled from the graph, so every operator of the kernel and of the build is
available in the language. The author, the same day: «так как язык не просто пишется на себе а рантайм собирается из графа, в языке будут доступны все егооператоры ядра и сборки тем или иным способом, поэтому одновременно с внесением операторов старайтесь их же и использовать в исходном коде везде».

**Actuals follow the common Expression rules.** `f(a b)` and `f(a, b)` give `f` two fields; `f(a; b)` gives it two
anonymous Structures ([separators](../../html/LMX_grammar.en.md#separators)). That form is correct and works,
because the grouper unwraps a Structure that holds one atom; it is only pointless, like `(((1))) + (((1)))`.
It stays in the tests, and code does not use it. Code writes `f(a b c)`; a comma may set off a complex
actual, as in `f(a, 1 + 1, c)`. Without the commas that call is the same, because an operator takes only its
immediate neighbours; the comma is for reading and as a safeguard. A semicolon closes a genuine short form such as `x: 1` or separates anonymous Structures.
A named actual `x := 1` is an ordinary Expression and follows the same rules as other actuals. The author, 7 December 2026: «"int: outcome Thread\execution\turn(child; 0; reading)" -- точка с запятой принимаются только поотому что группировщик раскрывает безымянные структуры с одним только атомом внутри, на самом деле ты записал три безымянные структуры. Оставь такие примеры как тест, но в кодепиши нормально через пробелы (разрешена запятая для читаемости и длястраховки от присоединения к выражению если вдруг случайно оператор выражения в аргументы попадет и съест чего-нибудь», «Эта запись сама по себе --не ошибка и должна работать, просто она бессмысленна как писать (((1))) + (((1)))» and «то есть записывайте нормально f(a b c) или если хотите явно разделить какие-то то сложные аргументы то f(a, 1 + 1, c) (Запись без запятых в последнем случае тоже корректна так как "+" съедает только непосредственны соседей».

**Closing several levels: a rule of coding style and of the current second check, not of the grammar.** A
dedent closes any number of levels, and no marker is required; the kernel's own parser needs none. Where a line
leaves more than one level at once, the former parser, still used as a second grammar check, needs a closer
before it. A blank line closes every open level, to the document root
([blank-line boundary](../../html/LMX_grammar.en.md#blank-line-boundary)): it is the closer where the line
returns to the root. Where the line stays inside an outer block, the complex inner case, the closer is `---`
(or `end:`) at the level that stays open; in a module body every such place is of this kind. A dedent by one
level needs nothing. The author, 7 December 2026: «лучше всего в таких случаях закрывать уровни пустой строкой и только если это какой-то сложный внутренний вариант -- закрывать "---" или "end:"» and «отсутствие закрытия одного уровня старый парсер пропускает -- все подряд закрывать не надо». Inside a block, `---` here plays a role like that of `;` in a line: it ends the deeper forms and returns to its own level. The author, 8 December 2026: «да он похожую  на ";" роль  теперь играет в некоторых местах, только в контексте блочной записи».

The same parser/checker boundary applies to the Python checks and the new kernel. The author's unfenced
`if/else/return` example parses, translates and runs with the return in the enclosing block
([clarification and plan](../../work_plan.md#parser-semantic-closure-20261206)).

An ordinary Structure form in CODE is a call, so a following sibling `return` belongs to the enclosing
CODE. In DATA a return describes the result. Return has no trailer role: an executable return from a
method is written inside that method's body. Both consumers preserve the source occurrence and its
parent. Reading a result description performs no return expression.

A form that is not shown in the model sources is looked up in the [grammar](../../html/LMX_grammar.en.md) and
the [semantics](../../html/LMX_semantics.en.md). If the first build needs it, it is added to the bootstrap
translator and to this list in the same change. `test`, `throw`, `catch`, `copy`, `merge`, `import`, `context`
and the remaining general Array operations are valid LMX and enter the kernel's own sources after the first build, when the kernel
itself translates them. The bootstrap translator refuses a form outside this list; it does not pass over it. In
particular it refuses a source that needs a check executed at build time
([first build](CORE.md#first-build)).

The earlier author-authorized temporary translator in **Python** is preserved outside `src/`:
[the archived bootstrap](../../lmx-dev/old/bootstrap/README.md). Its executable subset and explicit refusals are
listed there; [verification](../../lmx-dev/old/bootstrap/VERIFICATION.md) records actual results. This is the
narrow exception authorized in the [current plan](../../work_plan.md#python-bootstrap-order-20261206),
not a change to the language of the kernel. The translator emits C without executing LMX, and a rejected
source does not replace an existing output.

The archived bootstrap slice reported support for dense scalar/pointer Arrays, written-axis coordinate access, ordinary Array
copying and flat indexing. `length(S)` and `parent(S)` read the header of any Structure reference, and
`sys.changeParent(S P)` writes its parent; a visible declaration named `parent` or `length` shadows the query.
It does not implement all Array operations.
Record construction is limited to plain field models; whole-record receiving and models with methods or
computed defaults need an explicit extension. The C door uses a described symbol set and genuine C headers;
an unknown function does not acquire an assumed return type. Complete first-build `src/` is not yet present,
so passing these translator cases neither closes its future dependency manifest nor establishes B1/B2/B3.

### 0.10 One carried section, step by step

1. Name the mechanism and find its contract; write down the expected results of its self-check from the contract.
2. Find the former code of the mechanism and mark what serves a banned carrier.
3. Collect the argument sets of the remaining functions; equal sets become groups, helpers become subgroups.
4. Keep per-invocation state in formals and locals. Identify free names that need the outer owner.
5. Write the records of the data the mechanism owns.
6. Write the self-check in the same forms; run the form gate.
7. Add the row to the module ledger: what went where and what was dropped.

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

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser, which reads the square brackets as ordinary structure together with every expression and `{...}` region. Semantic analysis resolves each square Structure when the clean graph is built, by its position and content, operation first ([bracket contract](BRACKET_SUBPARSER.en.md)). After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

The graph builder uses the common grouper and knows every kernel operator. Across DATA and CODE it folds every subexpression whose operands are known and whose built-in operations give a defined result. A finished primitive occupies a `{type value}` record. Thus `x :int (2 + 2)` yields a leaf `x` holding `{int 4}`. Both `x := 2 + 2` and `f(2 + 2)` already contain `4`. The write to `x` and the call to `f` await execution. In `f() + (2 + 2)` the remaining addition uses the call result and `4`. Variables and user operators are handled at execution. [Primitives in the graph](LMX_semantics.en.md#primitive-graph-values).

An unresolved numeric atom retains its typed spelling, including any suffix, and its own name in the clean graph; it is not made into a ready `double` in advance. When a place's TYPE is known, the spelling fills its value directly at that TYPE's precision: `x :ldouble 0.1` obtains an `ldouble` value without an intermediate `double` or second rounding. A ready value keeps its actual TYPE and follows ordinary admission and explicit-conversion rules without being reparsed from its spelling. A built-in computation can give its ready result a canonical name, such as `4` for `2 + 2`. In `Numbers: 7 7`, the ordinary `(i)name` selector distinguishes duplicates; `7` and `0x7` remain distinct names.

The interpreter and translator in separate L3 Threads prepare process-wide tables for primitive, pointer and Array types. The descriptors used by finished graph records must be available before compilation. Each user Structure serves as its own type in its graph. For Structures, `satisfies` checks the contents required by the consumer. [Shared descriptions and local Structures](LMX_semantics.en.md#process-type-context).

Modifier metadata does not multiply TypeRefs. For each modifier the arena stores only the addresses for which it is true; absence means false. `const` and `case` apply to direct children of their written group, not recursively to descendants. A direct `case` child with a type head is a branch, not a variable declaration; deeper declarations retain their normal role. The translator consumes these marks while preparing code. Native L2 neither reads them automatically nor checks names or tracks graph accesses at runtime.

The translator resolves names, applies modifiers and checks known requirements. Compiled L2 operates on addresses, offsets and ready values. It performs no runtime name lookup, modifier processing or automatic checks. For `const: a :int 5` the translator can substitute `5` directly in a computation. Reading `a` or its `const` modifier from the graph is unnecessary.

An explicit graph read or write in L2 becomes a memory access by address. Native L2 tracks neither reads nor writes. A newly compiled entry takes effect at `endturn` after explicit compilation. [Native L2](LMX_semantics.en.md#native-l2-addresses).

Keep `for`, `if`, `merge`, `copy` and `import` records in the graph. Ordinary explicit graph assignment can replace them. The replacement does not run compilation or change prepared entries.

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

<a id="one-analysis-every-operator"></a>
**One analysis for every operator, logical operators and assignment included.** The grouper evaluates nothing.
It uses the kernel operation contracts and registered user-operator forms
([operator use](../../html/LMX_semantics.en.md#operand-receiver)). The method determines how each side
is consumed ([evaluation](../../html/LMX_semantics.en.md#expression-eval)). A VALUE is evaluated once on demand,
a PLACE identifies the destination, and a retained side is evaluated by the operator itself through `sys.eval`.
So `&&` and `||` evaluate their right side through `sys.eval` only when it is needed, and `:=` takes a PLACE on the
left and a VALUE on the right, converted to the type of the place, which the assignment keeps
([assignment in an expression](../../html/LMX_semantics.en.md#assignment-inside-expression)). Inside an actual, the PLACE of `:=` is the receiving
call's logical place, as in a whole-actual named supply, and the assignment contributes its value to the
expression (semantics 6.1.3, [section 6](../../html/LMX_semantics.en.md#assignment-inside-expression)):
`f(1 + (b := 2) + (a := 3) + 5)` gives the call the same flow as `f(11, b := 2, a := 3)`. Every operator,
assignment included, goes through the same analysis by this one mechanism; nothing is a reason to exclude one. The result is computed
once, stored at the node, and every consumer reads it. A side converted for its use, such as a condition or an
index converted to `size_t`, is first analysed as any expression. A different refusal text is only a different
admission of that node, never a separate path. The author, 7 December 2026: «запиши это правило в инструкцию по коду, нетвообще никаких причин их исключать, там все решается приоритетами и left right аргументами шаблона оператора» and «Там описан eval() оператор которым можновычислять left или right в шаблоне оператора, группировщик сам ничего не вычисляет -- операторы этим занимаются и приоритеты -- подмножество Си, все эти штуки могут работать единообразно и присваивание тоже» and «Надо проследить чтобы даже присваивание в выражении корретно отдавало именованный аргумент при вызове функции -- никаких исключений и отдельных веток f(1 + (b:=2) + (a :=3) + 5) равнозначно потоку f(11, b:=2, a:=3)».

The existing canonical-name/address information identifies a written receiver.
Prepared native calls use the admitted addresses and machine contracts. Do not
replace these with an independent opcode graph, a second source AST, or a
persistent global variable-binding registry.

Allocating a computed value or a copied graph result does not authorize rewriting
the source receiver that produced it. Explicit program writes keep their own
graph-memory contract. Namespace values and source records must remain
distinguishable in diagnostics and serialization.

### 2.1 Block boundaries

Indentation determines nesting. A dedent completes every level it leaves, including a decrease through
several levels, in both DATA and CODE. Explicit closing markers are optional. A line of 3–80 dashes
retains the fence's structural role described by the grammar.

A physical blank line outside protected literal/comment content completes the
whole current syntactic block through the root boundary. This is the common
level-completion mechanism, corresponding to the conceptual `-1` boundary
where a source `---` cannot itself be written. Several consecutive blank lines
are harmless.

Apply the exact rule and the [observations of blank-line closure](../../html/LMX_grammar.en.md#levels)
of the [grammar](../../html/LMX_grammar.en.md), including paired delimiters, Mix documents,
EOF, and protected text. A blank line does not invent a matching closing bracket
or silently repair malformed bounded syntax.

Verify an existing implementation before changing it. The requirement is not
grounds for a separate blank-line parser or a mandatory rewrite of an already
conforming common scanner.

In LMX examples, do not insert decorative blank lines inside a vertical block
that is meant to remain open. A blank line between completed top-level Structures
is an intentional boundary. Use a fence when that explicit grouping helps express the source;
indentation alone is sufficient for the ordinary completion of a block.

P0 stores `end: head` at its written level. The semantic consumer gives it the completion meaning
of the applicable context and checks the literal head: `dataset: harvest` names `dataset`, and
`matrix :[]` names `[]`. The source level identifies the relevant occurrence. Mix handles end through
its own semantic consumer over the same parsed graph.

Return describes a result in DATA and performs a return in CODE, at its written position. A method's
return action is written in its body. A sibling return after a call remains in the enclosing CODE;
it has no trailer role for the preceding Structure.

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
| `i :int 5` | A primitive declaration | Declare the corresponding execution place; repeated execution is distinct from a duplicate source declaration |
| `i := value` | A retained written form unless consumed by its declared contract | Write an already known writable place |

The type head supplies the type of a new atom, as in `i :int 5` or `ptr :@`. Use `:=` for a named initializer.
In `ptr :@ @myModel`, `ptr` is a void pointer to the named Structure `myModel`.
In `ptr :@Model @myModel`, the head requires the target to satisfy `Model`.
Both forms explicitly pass the whole named Structure. An existing pointer variable is passed by its value; prefixing that variable with `@` would take the address of its cell. Nested `Model: Other` remains a
Frame; it is not an alternative spelling of the typed declaration's candidate.

`i: int: 5` does not declare the primitive i. A structural declaration's name
does not become assignable merely because an expression appears after its colon.
The name of a declared Structure is bound permanently with or without `const:`. Use a declared reference variable to rebind a reference in the frame. To write into the clean graph, select the field by an explicit path and assign the value: `S\x := v` gives the field the value and keeps its declared type. A bare `x := v` is a write of a frame variable and is not published to the graph. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. The assignment stores a value and does not change the type of the place; the translator checks the value's type once, when the code is compiled, and the interpreter checks it on reaching the assignment ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)); native L2 checks nothing. Such a store checks no modifiers. A store by index is the physical write by the array rules: the value is assigned into the cell as is. `S\x := (k)` is a write into the clean graph, not into an array cell, so its right side is an expression and the value of `k` is stored. [Graph assignment](../../html/LMX_semantics.en.md#graph-fragment-assignment).

DATA and CODE retain distinct declarations at one level even when names repeat. A reference to an ambiguous name uses an explicit [occurrence prefix](EXPRESSION_ALGORITHM.md#occurrence-selection) in the graph, frame, call or named actual. Reaching one source declaration again follows its ordinary initialization and place rules.
With `x :int 3` in DATA and a reached `x :int touch()` in CODE, preserve two places at the same frame level. With DATA `i :float` and CODE `i :int 5`, preserve both types and addresses. `(1)i` selects the second place and `i` is ambiguous even when int is expected. Preserve the new head in `fresh :int 5`. Resolve shared `return: int` as a TYPE, independently of the head occurrence in `S\(i)int\x`.

`S\(N)field` selects a same-name DATA occurrence. `a[i][j]` and `a[i]\[j]`
have their distinct rectangular-index and reference-following meanings. Do not
repair one operation by changing the syntax or storage meaning of another.

## 4. Structural call, DATA, and return

Each call form executes the selected target `C` with `parent(C)` as its only DATA. A pointer call uses the dereferenced target. `call(@A @C)` fills the target’s inputs from `A`. A modifier in DATA preserves the root declaration role of the record it modifies. Keep all receiver edges when following an explicit path. [DATA traversal and namespace](../../html/LMX_semantics.en.md#data-root-declaration-execution).

| Form | Actuals |
| --- | --- |
| `call(@C)` | None |
| `call(@A @C)` | A |
| `C()` | Empty written tail |
| `C(args)` | Written actuals admitted by the common algorithm |

`call` has parameters `args` and `code`. The one-argument form requires code;
the two-argument form requires both.

The separate DATA argument, the builtin `data` name, `fncall`, and executable
`fn`/`sub` definitions are removed. Ordinary user names follow their current
resolution contract. The explicit lexical root `\` is fixed for the current
method activation; it is not a synonym for every nested Structure's immediate
parent. Bare `up` and `node` remain ordinary user names.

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
SumSignature :: (int: left right; return: int)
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

## 6. Resolve a target and fill known DATA places

The target is resolved explicitly by name/reference, including an occurrence prefix for an ambiguous target name. Do not select a declaration by arity or alternate readings of supplied material. Its DATA variables define the places and their order; computed declarations still contribute their declared type, while ordinary Structure definitions do not.

Process no actuals or one ordered actual sequence. The common grouper first identifies Expression boundaries and then processes each group within its own region. A data lmx link and a computed result retain their occurrence. During runtime Expression evaluation, remove single-element wrappers until an atom or the empty or multi-field group itself is reached. The source graph stores everything as written. Every group is an LMX Structure and Array. Map the resulting actuals to the known DATA places without turning inner fields into extra actuals. A whole structural pointer is `@Struct`. Obtain demanded values once under their consuming roles and retain completed effects.

Fill positions in order. Positional actuals can fill same-name places. A named actual selects a repeated name with `(i)name`. A named actual at its current position advances the positional cursor; naming another position disables it. Unknown names, duplicate supply and excess actuals are errors. Apply the selected target's admission, default, required and `context` policies. Bind each invocation’s own inputs. An error never retries another target or argument interpretation.

## 7. Passed declarations

A declaration passed as an actual in CODE is read as DATA. Retain the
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
actual-sequence mechanism preserves groups and processes lmx; parser and typed-leaf representation are unchanged.

When the accepted declaration is executed, its root declaration logically
supplements the executing code's root namespace. Physical source parents are not
rewritten; no fields are inserted into source code. Each reached invocation of the retained declaration executes
it again. The first creates the receiving local, and later executions update
the same place under repeated execution of that one source form.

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
[declaration arguments](../../html/LMX_semantics.en.md#declaration-arguments) and the
[required observations](../../html/LMX_semantics.en.md#declaration-observations).

## 8. Binding places and receiving `context`

The receiving declaration opts into contextual lookup. An ordinary caller field needs no modifier for reading or own-place filling. A direct contextual write to a selected caller place requires `context` on that source field and the same conditions that permit the corresponding lexical write. Without a visible receiving `context`, name resolution remains lexical and an ordinary empty input is not filled by a same-named caller field. The caller namespace overlays lexical sources only for names marked with `context`; the common resolver and ordinary place ownership remain unchanged.

The `context` modifier requires a typed declaration. In `context: x :int` the type is explicit. In `context: x :T` it comes from the previously declared `T :lmx`. In `context: x :type(sample)` it is the declared type of `sample`. Finding a same-named source never defines the type of `x`. Without the modifier, `x :T` and `x :type(sample)` retain ordinary lexical visibility.

In the actual parent's DATA, `x` occupies an input position. In CODE it declares a local place. Signature matching, reflection and `partial` preserve the input position and its type requirement. [Types and binding](LMX_semantics.en.md#context-binding).

Supplying a typed place follows ordinary admission rules. The translator rejects known incompatibility. The L2/L3 interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Compiled L2 uses addresses and performs no automatic checks. An explicit call to `satisfies` remains an ordinary program operation.

Filling an own typed or computed-type place gives it the current value or description without aliasing the source place. An explicit pointer can still reach the same target. A visible `context` declaration above the actual DATA can describe an external name. There the immediate caller's place may be selected transparently, or retained fallback supplies a working value. Moving that declaration into current DATA or CODE gives an own formal or local. Contextual lookup alone never extends a place's lifetime.

Explicit arguments, lexical access through `\`, and graph paths retain their contracts. The original `context` receiver stays in the clean graph; a physical path through its record is `S\context\x`. There is no separate source export flag or second graph of permission flags. Source `context` permits direct contextual writes only; it does not filter ordinary contextual reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.


A transparent place uses the caller's actual cell; admitted writes and initialization changes are immediate. Direct contextual writing requires source `context` and ordinary lexical write conditions. Retained fallback remains an own working value. A hidden native transport pointer does not change the LMX type or add a visible reference level. Reachability through A → B → C needs no forwarding-only declarations and no static transitive requirement union. Each receiving declaration independently permits contextual lookup. A suspended producer does not rebind dependencies to a later next-caller.

**Write permission.** Receiving `context` permits lookup. Source `context` permits a direct contextual write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source `context`. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. An assignment does not change the type of the place; the translator checks the value's type once, when the code is compiled, and the interpreter checks it on reaching the assignment ([limit of automatic checks](LMX_semantics.en.md#automatic-check-limit)).

## 9. Visibility and evaluation timing

DATA declarations — variables, const, named Structures and callables — are visible from their declaration onward in their DATA scope and below. CODE locals remain within their activation and its nested control blocks; the namespace walker never looks forward, and bare names do not resolve to a later
declaration. Namespace preparation does not expose future CODE locals or walk unentered branches.

A name is visible at a use when the walker has passed its declaration by the time that use is reached.
The walker passes the whole DATA of an owner before it calls its CODE, and the translator builds the code
accordingly. So a method may call by its short name a sibling method described later in that DATA.
A reference atom inside DATA, such as `A: B` before the declaration of B, does not get the later B.
R0 has no DATA: its declarations are CODE and appear as execution reaches them.

A nested declaration shadows the outer same-name declaration and may have a
different type. Repeated execution of one source declaration follows its existing place rules. Leaving the nested
scope restores the earlier visible binding and its write and receiving-binding properties.

Before an own declaration begins, a use can resolve by the ordinary outer path.
Do not pre-scan the entire body and suppress that use because a later declaration
shares its name.

Own frame values/descriptions are independent of their source under the accepted
activation contract. References retain their referenced targets. Unused computed
inputs do not run. Once an own input is demanded and initialized, later reads of
that activation place reuse its current value; removing dirty publication does
not mean reevaluating its initializer on every read. Reaching the same CODE
declaration again, in a loop or a later call, still runs its RHS and updates the
same place; a second distinct declaration of that name at the level is an error. Separate calls and
separate dynamic expression evaluations retain their own ordinary state.

For the [no-RHS inline case](../../html/LMX_semantics.en.md#inline-declaration-control), the new inner place is `uninit:int`:
the inline scope is not a new caller, and the stated actual caller has no x.
The existing outer x = 5 remains unchanged. A reached required reception refuses
the absent value. This is a consequence of ordinary caller autofill and distinct
inner declaration identity, not an outer-local copying rule. Retain that explicit
oracle in the [derived review case](REVIEW_NOTES.md#open-questions).

## 10. Operator shapes, links and effects

User operators are explicitly registered in `sys.operators`. Registration describes a prefix, suffix or two-sided form and, for a unary form, the attachment side. A unary operator adjoins its operand; a two-sided operator is separated by spaces. The translator reads these registered descriptions. User operators have the highest expression-precedence class. DATA field names do not determine registration, and an `operatorPriority` marker is not used. Each side consumes at most one occurrence; an Array or group may occupy that occurrence. The same ordinary method can be called directly.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

Determine the common operation type by the ordinary rules, including contextual literal types, and supply its descriptor to the method’s type input. This automatic type argument also applies to an ordinary generic call. Supply each present operand in its own position; on every operator use reset a missing declared side to `nil` and mark it unsupplied. A written numeric zero is supplied. Pass `depth := val` last only when depth is explicit, evaluating it once in its source context. Conversion, admission and consumption follow ordinary calls. DATA `required` checks supply before entry; CODE `required` checks the current invocation when reached. There is no `isArgument` operation.

The grouper selects occurrences without executing them. The operation consumes a value, PLACE, DATA or retained expression by its contract. After single-element wrappers are simplified, an empty or multi-field group is passed as one argument. `sys.eval` executes a retained occurrence only when explicitly required; pointer dereference does not run it. No speculative producer/default execution is used to settle a future lmx role.

A data link S is grouped within its own Expression region: with `S: 2 + 3`, `10 * S` means `10 * (2 + 3)` and yields 50. In `1 + 2 + S1 S2 + 4`, the space between data S1 and S2 separates two Expressions. With `S1: 3` and `S2: 5`, the results form the LMX group `(6 9)`; every result occupies one position, including an Array result. Any group is an LMX Structure and Array. During runtime Expression evaluation, the grouper removes single-element wrappers: `(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`. An empty or multi-field group remains one occurrence. The source graph stores every Structure as written. Computed results retain their occurrence; completed calls are not repeated. Known material is analyzed statically and unknown material continues after acquisition. Typed pointers support their target operations; assignment follows its separate RHS contract. None of this overrides TYPE, DATA, WHOLE or explicit source contracts.

LMX precedence is a superset of C precedence: corresponding C operations have identical relative precedence and associativity. LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`. Additional operations extend the scale; power retains its declared right associativity. The receiver `linear` processes left to right without priority comparison at that level. It processes each group within its own region under the common wrapper rule; side counts, argument roles and short-circuiting remain unchanged. Sequence effects explicitly in generated C; do not rely on C's unspecified operand order to reproduce LMX order.

Depth retains its existing input contract and zero-as-maximum standard Array policy. Names and ready priorities use the existing sys queries. [Full grouping implementation contract](EXPRESSION_ALGORITHM.md).

## 11. Import, copy, merge and slots

Copy takes one source, merge at least two, import at least one. Their ordinary source/role contracts are the same in DATA and CODE. Pass whole named sources explicitly, such as `copy(@A)` and `merge(@A @B)`. A computed lmx source/result continues through the common processor; do not restore alternate whole/expanded readings.

Copy creates receiving slots containing the addresses held in source slots. It does not copy the slot addresses, clone `{type value}` records, traverse/clone target graphs, or change parent. A destination-slot replacement leaves the source slot unchanged; a write to the shared record remains shared. Names stay associated with receiving-slot addresses.

Merge's model overlay occurs within that one operation; the destination is not an implicit model. The graph retains repeated Structures and literals. `struct\(i)field` selects a same-name occurrence. At one lexical level, same-name declarations retain distinct places. Import retains its root-constant filter and original identities/parents.

Merge deeply copies the complete used graph, including required referenced values and lexical chains to a zero parent, with one common source-to-copy map across all its admitted sources. Shared targets remain shared within the result, cycles remain cycles, and ordinary references and parent links are redirected through that map. Mutable copied material has distinct storage. Required ancestors do not become extra visible fields. A collector has its own slots and does not become a copied method's DATA merely by receiving its reference. Qualified `independent: immutable` branches retain their original physical references under the existing preflight and lifetime rules; reusable native implementation references retain their terminal implementation role. This graph-copying contract belongs to merge, not copy.

A copied method pointer uses its original parent/DATA. Independent mutable records require explicit construction. Changing a shared target's parent with sys is explicit and affects all aliases. The independent/ownership arena-relocation operation retains its separate copying contract. Written receiver records and anonymous-group boundaries remain in the source graph. [Composition](../../html/LMX_semantics.en.md#composition).

## 12. Memory, explicit editing, and native code

Read every graph record's type through its direct TypeRef. Use shared descriptors for
primitive, pointer and Array types. A user Structure serves as its own type.
The pointer prefix is immediately before
initialized payload: byteAddress(p)-LMX_POINTER_SIZE, loaded once to obtain the
metadata address. LMX_POINTER_SIZE is the platform-dependent pointer width
in bytes, defined as sizeof(TypeRef) in the C projection. It has no required
equality with sizeof(size_t); size_t is used for sizes/lengths. The one prefix
slot stores the direct pointer, without a second field. Align both pointer and payload, padding before the prefix;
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

Implement the [zero-payload `uninit` rule](../../html/LMX_semantics.en.md#uninit-zero-payload):
`uninit:T` for a scalar or pointer type that admits absence is its TypeRef only, with zero payload. No T cell or complete inner T record is preallocated in that case. An Array place obtains its instance descriptor when filled under the common argument/default rules; a supplied actual skips its default and a computed type is resolved locally first. The materialized Array is never uninit:Array, and a fully sized Array allocates fixed element storage. `struct\novalue := 5` is impossible: the translator and the
interpreter reject a write into the clean graph into a record without a value place.
With `i :int -1` the write `struct\i := 0` stores the value. Assignment in the execution
frame remains independent of the clean source graph. P01 is closed; stable
Structure descriptors and descriptor/index Array-element references keep their
separate contracts.

Known native→native calls remain direct C calls. Hidden autofill values can be
ordinary parameters; transparent places carry the required cell address; the
retained fallback gives an own place. Native locals do not require artificial
arena record headers.

`sys.check` and `sys.checkL3` return diagnostics. `sys.translate` returns L1 and
errors. These operations do not run the application or `test`. `sys.compile`
performs clean-graph preparation, translation to L1/C, the required build/test phase, and then, only if the tests pass, machine
compilation and registration. Build tests run in interpretation mode on the graph being accepted through the ordinary
receiving contracts, after the clean graph and L1/C generation and before machine compilation; they may call
checkers/candidates but do not launch the graph's application entry or recursively
discover all nested DATA tests.

Keep admission stages distinct. Construction establishes known interface facts
without speculative user/default/test execution. Reached interpreter calls use
standard `satisfies` and reuse an established match within its valid scope. Supplying a typed place follows ordinary admission rules. The translator rejects known incompatibility. The L2/L3 interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](LMX_semantics.en.md#automatic-check-limit). Compiled L2 uses addresses and performs no automatic checks. An explicit call to `satisfies` remains an ordinary program operation.

`sys.endturn` reaches the normal turn boundary through finally blocks, without
ordinary catch interception or returning to the call site; it does not compile,
check, or publish an edit itself.

Keep explicit helper operations in `sys.*`. `parent` and `length` retain their
ordinary public contracts. `sys.indexof` uses the common immediate-element
access for Structure/Array<@>; do not add a permanent reverse-index table just
to answer it.

## 13. Integration and focused acceptance

Use dependency-closed changes. Establish the physical/address contract needed
by the semantic change, implement the shared worker, and align interpretation
and translation before treating individual examples as proof of the whole
feature. Avoid a temporary compatibility behavior becoming an undocumented norm.

Migration of legacy source forms is semantic; [section 0](#from-c-scheme) gives the method for the kernel's own code:

- An old separate DATA argument is not mechanically renamed to args.
- An executable fn/sub definition becomes an ordinary Structure arrangement;
  a signature requirement becomes `Name :: DATA`.
- Use `copy` for one source and `merge` for two or more. A data link occupies one argument position.
- A whole named Structure actual is explicitly `@Struct`; an anonymous group retains its own boundary.
- Multiple DATA merges remain separate operations.
- Declaration actuals remain executable descriptions, not eager initializer values.
- Import retains its root-const filter and uses CODE arguments in every placement.
- Operator implementations adopt left/right and explicit properties.

A minimal acceptance set covers:

| Area | Observations |
| --- | --- |
| Parser | Written groups, blank-line/root closure, paired delimiters, preserved source forms |
| Selection | Explicit target/index, ordered DATA filling, named cursor, no speculative effects |
| Binding | Own values, transparent cells, fallback copies, receiving `context` opt-in and unmarked lexical controls, lifetimes |
| Declaration actuals | Retained DATA form without eager execution; positional supply even when the inner name matches an input; explicit outer named supply; ordinary admission; repeated step; body sees the receiving item and live source-context total |
| Signatures | Positional types, public signature names, candidate names/defaults, Used fields at every nesting level explicitly accessed by Consumer |
| Streams | Input count versus output count, grouping, empty output, no destination model |
| Graph copying | Copied stored addresses, shared targets, stable slot names and unchanged parents |
| Expressions | Three shapes, one right, consumer-directed evaluation, computed lmx continuation, short-circuiting |
| Native/interpreter | Value, type, selected address and write destination across the applicable three call directions (native → native, interpreter → native and interpreter → interpreter) |
| Thread/mail | One transport, ownership attachment, publication boundary, supervision distinct from lexical parent |

Reuse the detailed acceptance tables of the primary documents: the observations of
[binding](../../html/LMX_semantics.en.md#binding-observations), [callables](../../html/LMX_semantics.en.md#callable-observations), [operands](../../html/LMX_semantics.en.md#operand-observations),
[declaration arguments](../../html/LMX_semantics.en.md#declaration-observations), [field streams](../../html/LMX_semantics.en.md#field-stream-observations),
[Thread/Message](../../html/LMX_semantics.en.md#thread-message-observations) and [blank-line closure](../../html/LMX_grammar.en.md#levels). Record expected refusal, actual source inputs, reached values,
effect counts, diagnostics, and relevant addresses; a zero process exit is not
a substitute for those observations.

Use focused component checks for an isolated change. A full self-build or a full
suite has its own stage-boundary, ABI, format, or dependency justification; it is
not automatically required for every documentation edit or commit.

The maintained self-hosting kernel and its tests/build helpers are L2/L3 sources;
generated L1/C and the external C compiler/linker remain implementation artifacts
and host tools. Migration preserves assertions and actual native/interpreter observations rather than wrapping an old helper in a new launcher.

For a genuine self-build acceptance, record the actual generations: generation 1 from the
bootstrap, generation 2 produced by generation 1 and generation 3 produced by generation 2,
with the exact sources, toolchain and resulting artifacts. Generations 2 and 3 are equal byte
for byte. Do not infer the acceptance from one successful translation or from a comparison of
binaries that these replacements did not produce.

## 14. Handoff

Describe the concrete changes, their governing requirements, and the evidence
actually obtained. Keep implementation observations separate from intended
semantics. Do not alter an expected result solely to make a changed implementation
green.

<a id="unified-20261122"></a>
## Current type and sequence rules

Use `[]T`, `[extentExpression]T` and `@T` prefix forms. In TYPE each square dimension contributes an axis; VALUE/PLACE brackets remain indexing. The colon in `name :TYPE value` adjoins TYPE, while `TYPE:` introduces a declaration group. Keep both distinct from `:=` and preserve computed callable heads. The common parser retains complete expressions, and TYPE obtains needed values once in lexical order. `[](R)T` counts unspecified axes; `[R]T` constrains one axis. An Array instance appears under the ordinary rules for filling its declared place. A supplied actual replaces the declaration’s own default; an unused default is not executed. A computed type is evaluated in the current frame before storage for that type is materialized. With no actual, available lexical/contextual source or permitted initializer, required filling fails under the common argument rules; writing an Array type alone does not invent a value. An explicit empty Array is a value. A materialized Array has its own `Lmx(parent/length/storage)` in `value`, not an `uninit:Array` payload. Creating a typed pointer description alone does not create its target Array.

Static primitive, pointer and Array descriptions are shared across the process. A computed type retains the original structural expression, including its lexical context; each evaluation creates a description in the frame’s local type descriptor. No `[n0]`/`[e0]` name substitution or automatic process-wide interning is applied to that result. Local descriptions are ordinary Structures checked by `satisfies`. A type description remains available while a live value, returned result or admitted native binding needs it. Ready static `[][]int` and `[](2)int` share a description; `[]int` lengths 2 and 3 share TYPE; `[2][3]int` and `[3][2]int` differ. Names, initializer rows, actual length and reserve do not specialize TYPE. Type producers and signatures return references, and `types` is a sequence of description references rather than integer codes.

[][3]int and six flat elements determine [2,3]. [][]int with six elements is also
valid but retains two unknown extents, even when explicit rows validated [2,3]
during construction. A single missing size can be derived from length divided
by a positive known product when exact; several unknown sizes stay unknown.
[0][]int: [] and [][0]int: [] are valid incomplete zero shapes; [2][0]int: []
is fully specified. Reject proven contradictions, irregular explicit rows,
negative/noninteger sizes and impossible products. Lack of dimension information
fails only when a reached operation needs it. Never retain hidden per-value shape
or reconstruct runtime dimensions from discarded initializer rows.

The primary Lmx is always parent/length/storage. Fully specified extents mean fixed storage allocated at creation, no capacity, and no resizing. Otherwise the Array is dynamic and its reserve is proportional to the specified axes. For dynamic Arrays only, capacity=length needs no additional reserve entry; a larger reserve uses the existing compact association. sys.capacity reads the dynamic reserve or its length fallback. Explicit dynamic reserve/resize preserves TypeRef, element stride and written constraints; lifetime/access proofs require valid guards after mutation. Array assignment itself preserves the descriptor, length, backing address and reserve and copies elements only after preparation/admission.
No capacity-specific TYPE, extra Lmx field or hidden shape storage is allowed.

Compatibility is directed admission between complete descriptions, not pointer
equality. Testing an existing ready object against another type does not retag or copy that object. Actual Array assignment is a separate storage-copy operation that preserves the destination TypeRef; pointer assignment retains the source pointer type for admission and does not retag its target. Generic consumers admit compatible types; they cannot demand equality
with bare []T when a fixed-size [5]T also satisfies the intended contract.
Copy preserves the declared TYPE; restore reconstructs the appropriate shared or local description and relocates TypeRefs. A dynamic reserve may become length without changing type; a fixed Array has no capacity. Same-context attach preserves addresses and keeps metadata alive for every
live record, saved TYPE or native binding after donor release. Type descriptions
have finite bootstrapped meta-descriptions with ordinary graph cycles if needed.

`type(obj)` yields the declared type. For an Array it is its declared type description, shared when static and local when computed.
sys.descriptor(TypeRef) returns that SAME immutable Structure. This more specific
canonical TYPE contract takes precedence; user field layouts/names do not choose
it. Ordinary Structure/Array arguments retain the three primary-field addresses;
the no-argument current-DATA contract is unchanged. There is no integer lookup or
arbitrary-int pointer cast. Expose only facts of the complete LEFT and common
storage/compatibility rules; dynamic instance capacity remains sys.capacity(obj).
Fixed Arrays have no capacity.
[TYPE descriptor](ARRAY_STORAGE.en.md#type-descriptor),
[complete representation](ARRAY_STORAGE.en.md#array-profiles),
[sized forms and derivation](ARRAY_STORAGE.en.md#sized-postfix).

The new kernel uses this TypeRef layout from its first build. Integer type codes, reads of a
tag before the payload by a fixed offset of four bytes and tag-width assertions of the former
sources are not carried over ([section 0](#from-c-scheme)). Native entries and loaders use the
matching TypeRef width and alignment and relocate type addresses rather than serialize them.

Use an explicit square initializer for an anonymous typed array, preserve arbitrary
pointer depth and distinguish []: pending from []@: pending. Universal sequences
inspect actual dense/reference storage; they do not cast dense T to void**.
Keep callback defaults and omitted actuals intact. Only the documented one-level
right-container opening is permitted; no P0 unwrap or private array/regex parser.
Use Message for concurrency. Runtime graph editing remains independent of optional
native compilation. [Normative details](CORE_SEQUENCES_REGEX.en.md).
