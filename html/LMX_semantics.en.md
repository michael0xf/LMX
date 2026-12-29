# Lingvamyxa (LMX): language semantics

The [grammar](LMX_grammar.en.md) describes LMX notation, this book describes its meaning and execution, and the [guide](LMX_semantics_guide.en.md) illustrates the rules.

## Contents

- [0. One notation for data and programs](#scope)
- [1. Language levels and execution](#language-levels)
- [2. Values and their descriptions](#values)
- [3. Structures, Frames and names](#identity)
- [4. Written forms and their boundaries](#construction)
- [5. Data, declarations and calls](#resolved-head-consumption)
- [6. Expressions and operations](#assignment-inside-expression)
- [7. Callable Structures, signatures and arguments](#callables)
- [8. Results and return](#return-in-data)
- [9. Type checking and qualifiers](#admission)
- [10. Branches, loops and failures](#branches)
- [11. Addresses, links and pointers](#lmx-link)
- [12. Arrays, storage and indexing](#arrays)
- [13. Field paths and graph navigation](#references)
- [14. Assignment, copy and merge](#assign-known)
- [15. Methods and cooperating programs](#methods-and-programs)
- [16. Machine code and external runtimes](#external-runtimes)
- [17. Runtime names, DATA and activations](#context)

<a id="scope"></a>
## 0. One notation for data and programs

In LMX an address book entry and a method description both consist of fields. An ordered collection of fields is a **Structure**. A field can hold a simple value such as a house number or refer to another Structure such as a city record. The Structures and their links form a **graph**.

![Each address has its own house number. Both refer to the same city record.](figures/LMX_semantics-city.en.svg)

How does a program tell an address from an instruction? That depends on what reads the fields. A **method** is an operation that takes arguments. Its rules, or **contract**, specify which argument to evaluate, where to read a name and which body to execute. Storing a record alone performs no action.

### 0.1. Structural data

Structures represent records, [configurations](reading/configuration.en.md#reading-content), [tables](reading/spreadsheets.en.md#reading-content) and program bodies. Nested fields define a hierarchy. A table method groups consecutive fields into rows according to the column description.

In LMX, field order matters even when every field has a name. When exchanging data in [JSON](reading/json.en.md#reading-content), put the name/value pairs in an [array](operators/document-json.en.md#purpose-arrays) in field order.

The [grammar](LMX_grammar.en.md) illustrates these forms with a tree and a table.

### 0.2. Overlapping marks and documents

[**Mix**](LMX_grammar.en.md#mix) adds marks whose ranges can overlap. Several marks may apply to the same source position without having to form one nested tree. The parser retains the marks. A document method reads them together with the fields and rows. The [Mix section](#mix) describes mark processing and navigation.

### 0.3. Executable expressions

Calls, calculations, branches and stored state use the same structures. LMX **storage** holds a sequence of pointers to values and structures. A sequence can contain several expressions. The [grouper](#grouping-and-evaluation) determines their boundaries.

The **lexical parent** (`parent`) of a nested Structure is the Structure in which it is written. Parent links alone give a set of trees. Additional references connect them into a graph. The [addressing section](#worldwide) explains how to refer to objects in other processes or on other machines.

<a id="program-representation"></a>
<a id="no-working-graph"></a>
<a id="graph-and-methods-binary"></a>
### 0.4. One program graph

The program consists of its complete LMX graph and compiled methods. The graph remains available for interpretation, inspection, editing and further compilation. It retains Structures and typed primitive leaves, including records used as operators, modifiers and calls during execution.

The parser first identifies names, numbers, signs and groups. It reads each operator in the grammar as one [**atom**](LMX_grammar.en.md#atoms), an indivisible part of the notation. This includes compound signs such as `:=`, `**` and `<<=`. The parser does not evaluate expressions.

The builder turns the parse result into the **pure graph**. A shared grouper finds operand boundaries and orders the operations. Wherever kernel operators suffice, the builder records [finished primitives](#primitive-graph-values). This includes call arguments and the right side of an assignment. When a method must run, the graph retains [a description of the computation](#primitive-declaration-is-the-element).

Only errors that prevent grouping or recording a final primitive can stop the build. The builder imposes no other restrictions on names or forms. The compiler checks what a name denotes as it follows the call tree.

The interpreter and compiler work with this graph. The interpreter starts first because [admission](#admission) may require running a `test`. Semantic checks cover the selected bodies and the data they use. Other grammatically valid fragments can remain in the graph even if no method uses them.

The program changes and serializes the graph through explicit operations. The state of an individual call is stored separately from that graph.

[Inspect the fields](operators/graph.en.md#base-field-paths) of `send(2 + 2)` in the [finished graph](#primitive-graph-values). The argument already holds `4`. The addition took place when the graph was built, before `send` ran.

<a id="language-levels"></a>
## 1. Language levels and execution

LMX levels identify language profiles and translation stages:

| Level | Role |
| --- | --- |
| L0 | Native processor or virtual-machine instructions. |
| L1 | The intermediate language lowered to C99. |
| L2 | LMX with direct machine interfaces, written as `c.*`. |
| L3 | LMX with checked operations and without direct `c.*` interfaces. |

For a processor, the translation stages are L3 → L2 → L1 → C99 → L0. A virtual-machine implementation can translate L3 directly to L0. Source profiles use `.lm2` and `.lm3`; `L1` and `L3` are ordinary names rather than methods that select a level. L2 source is placed under `L2:`. An `.lm2` file supplies that wrapper around its contents.

### 1.1. Checked and machine operations

L3 supports structural calls, graph changes, arrays, pointers, tables and local actors. L2 additionally provides direct machine interfaces, written as `c.*` under `L2:`.

The interpreter for L2 and L3, and compiled L3, check no more than the JVM does ([limit of automatic checks](#automatic-check-limit)). After compilation, compiled L2 runs `satisfies` only when the program calls it explicitly. See [`satisfies`](#admission) and [machine operations](#external-runtimes).

### 1.2. Interpretation and compilation

[The interpreter](LMX_semantics_guide.en.md#binding-executors) executes the LMX graph; the translator builds machine implementations of its methods. An L3 Thread runs a turn in one mode, native or interpreted; the mode is chosen at `endturn`, not for a call or a method. Calls in each mode are described in [15.5.1](#one-owner-one-active-turn).

A source file is itself a Structure. Its execution starts at the beginning of that root; `Main` and `start` are ordinary names, not alternative entry points. [§17.1](#root-entry) describes root entry and activation creation.

<a id="values"></a>
## 2. Values and their descriptions

A **primitive** is a direct value such as an integer, a floating-point number or an address. A **Structure** organizes fields that can refer to such values or to other Structures. An **Array** stores an ordered sequence of elements under one element requirement. A rectangular Array keeps its elements together; nesting graph objects is a different relationship.

A **place** is a storage cell for a value. A type description specifies the expected properties, such as an Array’s element type and dimensions or a method’s inputs and result. **`satisfies`** checks compatibility. **Consumer** is the expression using the supplied fields; those are the fields checked. The conversion table determines primitive compatibility. A **signature** specifies input and result types in order. The full algorithm is described under [`satisfies`](#admission).

A reference keeps the identity of its target. A **link** is a mention of a Structure by its name, the atom `Struct` in the text; it has no cell of its own. In an evaluated expression the contents of the Structure are grouped within their own region; the receiving method obtains a value or reads fields under its contract. `@Struct` is the address of the Structure. A variable of type **`lmx`** is a typed pointer to any Structure, `ptr :lmx @Struct`, and not a link: it has a place of its own, and `@ptr` is the address of that place. The full [rules for links and pointers](#lmx-link) follow after calls.

### 2.1. Values and type descriptions

Runtime values are allocated in storage regions called **arenas**. In `{type value}`, `type` holds a **TypeRef** to the complete type description and `value` holds the value bytes. For primitives, pointers and Arrays this description is **canonical**. Equivalent requirements in one context share an immutable descriptor. A user Structure serves as its own type description.

In a Structure field, the address of an initialized record points to the start of `value`, with the TypeRef immediately before `value`. A primitive leaf is not itself a Structure. The representation of absence follows below.

An Array stores elements of its declared type directly: `[]int` holds `int` values and `[]char` holds `char` values. Its **descriptor** is the stable record describing that instance and its element storage. Untyped `[]` has implied element size `sizeof(unsigned char)`, one C byte, and can hold arbitrary flat data copied bytewise. The detailed type and storage rules follow under [Arrays](#arrays).

### 2.2. Empty and absent values

An empty Structure is a present value, distinct from zero and from absence. In the table below, an occurrence means one field in Structure f’s body; a and b denote ordinary data.

| Source | Contents of Structure f |
| --- | --- |
| `f()` | Empty. |
| `f(())` | One empty group. |
| `f(a b)` | Two occurrences. |
| `f((a b))` | One group containing two occurrences. |

During expression evaluation, the grouper removes single-element wrappers until it reaches an atom, an empty group or a group with several fields. Such a group remains one argument. Removing wrappers leaves the source graph and the type and dimensions of a typed Array unchanged.

If a method expects a type description (TYPE), data (DATA) or a whole object (WHOLE), it reads the argument in that role. Only the occurrences it needs are evaluated. Reusing a value does not repeat its side effects. The [grouping examples](#expression-structural-grouping) show both cases.

`None` is defined by the receiving type. A type without a definition of `None` does not admit it. There is no universal missing-value encoding, and `0` remains numeric zero and logical false. For example, a Boolean profile may use the range −1…1 with `None = −1`, false = 0, and true = 1; that profile does not determine other types' representations.

<a id="uninit-zero-payload"></a>
An uninitialized primitive has a representation of its own. In `x :int` the `int` requirement remains. The graph record contains only a [TypeRef](#type-reference-layout) to the canonical description of an absent `int` and **zero value bytes**. It holds neither an indeterminate number nor space set aside for a future `int`.

This distinguishes [an absent initializer, integer zero and a null pointer](LMX_semantics_guide.en.md#absent-or-zero). The difference matters both when writing a local variable during a call and when addressing the source graph directly.

<a id="type-reference-layout"></a>
### 2.3. Where a value's type is stored

In a `{type value}` record, **TypeRef** holds the address of the type description. For a user Structure the Structure itself serves as that description.

For an initialized tagged record whose payload begins at byte address `p`, its TypeRef cell is immediately before the payload:

```text
TypeRef cell address = byteAddress(p) − LMX_POINTER_SIZE
LMX_POINTER_SIZE      = sizeof(TypeRef)
```

The formula describes the record layout in memory. `LMX_POINTER_SIZE` is the platform size of a pointer to a type description; this is not LMX address-operation syntax.

An explicit ready field address such as `@(S\x)` can identify that payload address. Bare `S\x` normally supplies a value. An absence record has no payload address from which to step backward. Dense Array elements and arbitrary native locals do not acquire individual TypeRef prefixes: their container or place already supplies the type contract.

Within one context, references retain ordinary ownership and lifetime. Restoration in another context finds or creates shared canonical type descriptions and relocates the references to them. Native modules use the same TypeRef representation.

<a id="descriptions"></a>
### 2.4. Describing and converting values

An application can express additional requirements on a primitive as an ordinary Structure and supply that model explicitly. One primitive can be checked against several models. Its TypeRef continues to identify the canonical primitive description.

A description distinguishes **meaning** from **machine representation**. Meaning can be a count, integer, rational number, profile-precision number, complex number, atom, address, opaque resource, or absence of content. Representation specifies width, signedness, range, and target spelling. Equal storage does not imply equal contracts: Boolean and int8 can use the same representation while allowing different values.

A profile describes these properties with fields such as `cell`, `semantic`, `numeric`, `integer`, `floating`, `reference`, `opaque`, `width`, `signed`, `range`, `spelling`, and `convert`. The profile chooses the names. The conditions in `test` run during `satisfies`; the presence of `range` or `width` alone performs no check.

The numeric contract chain is flag → nonnegative integer → integer → rational → profile-precision number → complex number. Nonnegative integers include zero. Addresses, atoms, and opaque resources have separate contracts. The unit value, a value with no content of its own, is an empty Structure, written `()`; `void` means no cell content. A machine floating-point type does not represent the mathematical set of all real numbers.

Text, images, decimal notation and machine words become graph values when the appropriate method recognizes or decodes them. A format name specifies a representation without adding a fundamental value category.

<a id="double-type"></a>
### 2.5. Floating-point values

In binary, `1.5` and `2.5` each need just one digit after the point. The binary expansion of decimal `0.1` repeats indefinitely, so a binary [floating-point format](reading/floating-point.en.md#reading-content) can store only an approximation. Printing fewer digits can hide the [rounding](operators/math.en.md#purpose-rounding) error.

[`double`](operators/types.en.md#type-double) is the primitive profile-precision floating-point type. Its representation and machine arithmetic are those of C99 `double` on the target platform. Ordinary declarations and type forms apply:

```lmx
double:
    x := 1.5
    pending
margin :[3]double [1.5 2.5 3.5]
```

The variable `x` receives the value `1.5`, while `pending` has only its declared type, `double`. This state is called typed absence.

The [C99 rules](LMX_grammar.en.md#numbers) govern the spelling of numbers. A source numeral retains its typed spelling until the representation of its value is selected. In `x :ldouble 0.1`, the declaration supplies the representation, so the initializer is read directly at `ldouble` precision. A suffix such as `f` or `L` specifies the precision of the literal itself. A later conversion follows the usual admission rules.

In `a :[2][2]double [2 0; 0 4]`, the element type is already given on the left, so representable literals on the right initialize double elements directly. No intermediate int Array is built for later conversion. This rule applies to the written initializer; an already computed numeric value retains its own type.

<a id="primitive-graph-values"></a>
#### Finished primitive values throughout the tree

For every assignment, initializer and supplied argument the graph builder stores all fully determined primitives in `{type value}` records. The common grouper establishes operand boundaries and operation order. The builder knows every kernel operator, including operators spelled with letters. When their operands are known and the result is defined, it computes that result during construction. This rule applies throughout DATA and CODE, including nested expressions, type counters, Array elements and return values.

**Where does the result type come from?** The builder and interpreter share a grouper and the same rules for operations. The result agrees with translating the expression and compiling the generated code as C99: the code generated after the operand types are selected, not the source text copied into C. So `0.1 + 0.2`, two unsuffixed numbers, is exactly 0.3 and not the sum of two C `double` values; an operand of a machine type or with a C suffix computes as C does. The expression itself determines the result type.

For an unsuffixed number the [numeric type](#mathematics) table selects a type that can represent its value exactly. Candidates include [machine types](operators/types.en.md#machine-types), [large integers](reading/big-integers.en.md#reading-content) (`bigint`), `decimal` and `real`. When the operands are known, the grouper applies the usual conversion rules for those types.

Translation invokes the grouper again. At that point the requirements of variables and user methods are also known. The inferred type is converted to the required type where necessary.

| Written form | Graph contents | Work left for execution |
|---|---|---|
| `x :int (2 + 2)` | A directly named leaf `x` with record `{int 4}` | Use the value when consuming the declaration |
| `x := 2 + 2` | An assignment with a finished right operand `4` | Write to the selected place when the assignment is reached |
| `send(2 + 2)` | A call with one finished argument `4` | Pass the argument and call `send` |
| `return: x + (2 + 2)` | A return adding `x` and `4` | Read `x`, add and return the result |
| `y :[2 + 2]int` | Source head `[2 + 2]int`, computed extent 4 | Apply the ordinary Array declaration contract |

A numeric constant under [`const`](#qualification) with a finished record is also known to the builder. A variable, user call or user operator leaves the part of the expression that depends on it in the graph. For example, `f() + (2 + 2)` retains the call and addition of `4`.

Grouping alone executes no user code and makes no write to a destination. Effect order, conditional evaluation and argument group boundaries are preserved. A side effect cannot run at graph construction and an undefined result cannot be assigned an invented value.

#### Literals and field names

While an expression awaits selection of a numeric representation, its numeral remains a typed spelling in the graph. The value of a parser record of type `literal_spelling` points to the full text, including radix notation and suffix. The same applies to a standalone `0.1` whose representation has yet to be selected.

When a direct initializer has a known destination type, the builder reads the original spelling under the admission rules and creates the destination's value record. A ready machine value keeps its actual type. In particular, consuming a ready C99 `double` uses the applicable admission or explicit conversion.

A free numeric atom has its own name: the full spelling, including radix and suffix. `7` and `0x7` remain different names even when their numeric values coincide; a string key such as `"0x7"` follows the [common key rule](#field-name-keys). In `Numbers: 7 7` the two occurrences share the name `7` and use the ordinary `(i)name` selector; they can also be selected by `Numbers[0]` and `Numbers[1]`. This is not a transfer of a name from an intermediate record to a separate ready numeric record.

For a standalone number obtained by computation the canonical spelling of the result supplies the name. Thus `2 + 2` gives the name `4`. A leaf with an explicit declaration keeps its name. For `x :int (2 + 2)` in `S` the path `S\x` selects the record `{int 4}` named `x`. Accessing a literal by name declares no frame variable. Dense Array elements retain the Array storage contract.

### 2.6. Selecting a conversion

The conversion table specifies primitive compatibility and conversions. User Structures share the Lmx representation; `satisfies` checks the fields used by Consumer, their types and qualifiers.

A **converter** is a callable selected from type descriptions and their composition. Checking its availability does not run the conversion. Calling it performs the conversion and checks the specified range, representation, precision and other conditions.

The built-in conversion between integer types keeps the low bits of the value and does not fail, as on the JVM: `u16(255) → u8` gives 255, and `u16(256) → u8` gives 0. A conversion to `bool` is not of this kind: zero gives 0 and any other value gives 1. A converter that the program supplies can check the range and refuse. Converting `1.5 → i32`, or accepting an in-range loss of precision, requires an explicit numeric-profile rule. Proven range inclusion may avoid a redundant machine instruction without weakening the semantic requirement.

Descriptions can be composed with ordinary `merge`. A compatible later model field replaces the corresponding earlier slot; a new field is appended. Fields describing width, range, or spelling do not create arithmetic operations by themselves: those operations are callable expressions. Likewise, an opaque `FILE` identity does not prove that reading or closing a resource is valid; the receiving `File` contract supplies those requirements.

Each executing L3 Thread has its own graph and conversion permissions. All threads in a process share the descriptions of primitives, pointers and Arrays.

<a id="conversion-context"></a>
### 2.7. Shared types and permitted conversions

<a id="process-type-context"></a>
#### Shared type descriptions and local Structures

The translator and interpreter run in separate L3 Threads and use the process-wide type tables. They prepare canonical descriptions for primitives, pointers and Arrays. Before a graph enters compilation, the descriptions referenced by its finished records must be available. When a new requirement becomes known, for example `[n]int` once `n` has a value, the same mechanism finds or creates its complete type description. Instances of `[]int` share a type. Each instance has its own `storage` and length.

A user Structure serves as its own type in its graph. It has no entry in the process-wide type table. Two independently constructed Structures may supply all the same fields required by a consumer. For [admission](#admission), `satisfies` checks their contents against that consumer's requirements. [Branch selection](../docs/spec/LMX_semantics.en.md#choose-type-branch) checks exact key identity separately.

Each actor has its own conversion policy. A child inherits it. A message uses the recipient’s policy. See [external runtimes](#external-runtimes).

`T :lmx` declares an ordinary call input. Several inputs and the result may use its value as a type. Each call supplies its own `T`. Structural admission checks the fields and operations the consumer uses.

To convert a primitive, a method uses a permitted route from its actor’s conversion table. Without such a route, the conversion is rejected. An argument is converted to the input type before the body executes; the result is converted separately to the receiving place’s type. A cached route must retain the same selection.

<a id="identity"></a>
## 3. Structures, Frames and names

A Structure has direct fields in a definite order. A field may point to another Structure, and the target has an actual lexical **parent**. These parent links form the lexical trees; additional references can connect them without changing a target's parent. Field order, object identity and the spelling used to reach an object are therefore separate facts.

### 3.1. Identity and lexical ownership

Two equal values need not be the same object. A live Structure, Array descriptor, or local Message retains its physical address, which identifies that object inside the process. Storage can grow by adding regions without moving existing records. Array element storage may be resized separately from its stable descriptor.

A lexical parent tells where a Structure belongs in its tree. Storage ownership tells which execution/storage owner is responsible for its memory. These relationships are independent. Attaching another Message's storage preserves existing lexical links; it neither turns the adopted root into a lexical child nor inserts a reference to it into the recipient's root.

When executed, `independent` cuts the constructed value’s outer lexical link. Dynamic argument lookup has a separate purpose: obtaining allowed inputs from the caller. Neither operation redefines object identity or memory ownership. Hierarchical index-chain addresses belong to the [distributed placement model](#mix), rather than to local identity.

<a id="source-frame"></a>
### 3.2. Frames

A [**Frame**](LMX_grammar.en.md#frames) is a way of writing a Structure with a head and a body. For example, `f(1)` records Structure f containing one atom, 1. The record is not marked as a call or declaration: its use depends on its semantic role.

When that form is reached as executable code (**CODE**), its head selects a method and its body fields supply the arguments. The method may read them as values, declarations, expressions or a body retained for later execution. Thus `print("Hello World")` and `print: "Hello World"` call print when executed; outside that role they remain Structures containing a text field.

During traversal a namespace binds names to places. The traversal reads a graph slot's stored value address and obtains the field name from that address.

<a id="fields"></a>

### 3.3. Exact names

A written identifier's key contains its length and every original token byte. Case and Unicode bytes are preserved. Backticks that shield a token are part of its name: `x` has bytes `78`, while the token `` `x` `` has bytes `60 78 60`. The token `` `a+b` `` is one five-byte name.

<a id="name-bytes-example"></a>
A **grapheme cluster** groups one or more code points into a unit of text. For example, an application can move the cursor past a letter and its accent in a single step.

The letter `é` has two spellings. One code point `U+00E9` takes two [UTF-8 bytes](reading/unicode-text.en.md#reading-example-unicode-text-bytes), `C3 A9`. A letter `e` followed by a combining acute accent has two code points, `U+0065 U+0301`, and three bytes, `65 CC 81`.

An application can use [normalization](operators/text-unicode.en.md#purpose-normalization) to put both spellings in a common form. LMX name lookup distinguishes them by their original bytes.

Built-in, user and imported names use the same comparison rules. **Interning** stores equal spellings as one shared string in the name table.

The value-address-to-name table stores graph field names. For example, a free literal `0x7` has the name `0x7`, while the field in `x :int 7` has the name `x`. The [rule for numbers](#primitive-graph-values) also applies inside expressions. A namespace determines which place a name denotes during the current traversal. The table does not store these resolution results. A graph transfer interns the spellings in the receiving context. Anonymous fields remain anonymous.

<a id="field-name-keys"></a>
### 3.4. String keys

Some system operations select an object by a name supplied as a string. For example, `sys.priority("+")` queries the priority of the operation named `+`. The key consists of the length and bytes of the `[]char` value; the double quotes delimit the string literal. A computed string is used in the same way, and its expression runs once. The [`sys.priority` contract](#expression-priority) determines where to find the operation and what result to return.

When an operation accepts one name, the entire string value forms one key: for example, `"A\\B"` supplies a name containing a backslash. A byte with code 0 (NUL) is invalid in such a key and is rejected before lookup or registration. A zero-length name, a name consisting of two backticks and absence of a name have distinct representations. These rules belong to name operations; ordinary string data retain their own type and contents.

<a id="primitive-declaration-is-the-element"></a>
### 3.5. Single records and declaration groups

A single `S: x :int 10` stores the named record `{int 10}` directly under S; the value path is `S\x`. The name `x` is in the common `address → name` table. S's `storage` holds a pointer to the value; there is no intermediate `int` field.

The group `S: int: x := 10, y := 20` remains a named `int` field containing a dense `[2]int`. Its values are contiguous, and element names come from the same common table. The paths are `S\int\x` and `S\int\y`. Repeated type groups use ordinary occurrence selection, for example `S\(1)int\x`.

The complete computation in `x :int f()` is retained. Reading its source record through an [explicit path](#path-reads-no-execution) does not itself run `f()`. An actual argument suppresses the default when a call place is filled. If the common rules cannot fill a required place, the call fails; a formal record without a default is not a finished value.

Modifiers and control forms retain their written nesting, so paths through `context:` or `if:` include those Structures. Source restoration distinguishes a single record from a declaration group rather than inserting a type head between every owner and field.

<a id="construction"></a>
## 4. Written forms and their boundaries

Grammatical parsing builds the written Structure and determines its field boundaries and order. Compact, short and vertical forms express those fields in different ways. When a form is used, the selected operation reads its fields under its contract. Simplifying wrappers during Expression evaluation does not change the stored Structure.

Parentheses form an ordinary bounded Structure. Its consumer determines whether it serves as data or an executable body. The body of `f()` is empty, while `f(())` contains one empty group. Calling `f(())` passes that empty group as one argument.

A semicolon follows its common rule inside a bounded body: `(1; 2)` and the body of `f(1; 2)` each contain two unnamed one-element Structures. If a short form is open, `;` closes it. Otherwise it separates unnamed Structures in a block or bounded body. The [separator grammar](LMX_grammar.en.md#separators) describes their construction.

### 4.1. What the source graph contains

<a id="complete-source-graph"></a>
The source graph holds Structures, their fields and retained comments. The role of a Structure determines whether it is read as data, a declaration, a method call or an expression. For example, `x :int calculate()` lets a reader inspect the call `calculate()` itself. Neither building the graph nor following the path to the call runs the method.

A terminal primitive record has a compact representation. In `count :int 7`, the containing slot refers to the arena record for the initialized `int` value, and the name table associates `count` with the value address of that record. Thus `S\count` selects the value itself. Ready pointer values have the same primitive treatment. Their declared pointer type and stored address remain distinguishable from the address of the pointer variable.

Forms used as calls, modifiers, `import`, `copy` and `merge` remain written Structures after their results have been obtained. Execution changes working places or produces explicit result values while preserving the program’s source graph.

A blank physical line closes all open blocks and resets the level to 0, as `---` does at level 0. It is therefore not inserted as formatting inside a continuing block.

<a id="resolved-head-consumption"></a>
## 5. Data, declarations and calls

### 5.1. Form boundaries and arguments

The parser determines a Structure's head, field boundaries and field order. Processing preserves these boundaries: an operation does not take neighboring fields from outside its form.

First identify the operation. It determines the role of each field.

| Form | What the name means |
| --- | --- |
| `x :int 5` | Declare a variable `x` with initial value `5` |
| `x := calculate()` | Select the existing place `x` and store the result of `calculate()` there |
| `Signature :: description` | Name a description of inputs and result `Signature` |
| `catch` with a failure name | Identify the failure to handle |

A name in any of these positions does not itself call a method.

<a id="receiver-context-invariance"></a>
Consider `f(x + 1)`. In executable code (CODE) this calls `f`. If `f` expects a value, it receives the sum. If it expects a body to execute later, the expression can be kept. Ordinary data (DATA) likewise preserve the complete form `f(x + 1)`. Where does a call find the rules for `f`?

<a id="data-code-roles"></a>
### 5.2. DATA and CODE at a call

**CODE** is the Structure `C` that we call. **DATA** is its immediate parent, so `DATA = parent(C)`. It describes inputs, defaults and the result. A target without a parent has no DATA.

These are roles that Structures play in a call. Another path to the same method, even through a modifier, leaves its parent unchanged. Both paths therefore use the same declarations.

Each call has a working state, its **activation**. A name identifies a **place** from which a value can be read or to which it can be written. Together these places form the **call frame**.

A common header describes inputs. Each call owns its declared input places and CODE locals. Updating a working place preserves the source record with its head and body (Frame). See [the call model](#method-parts).

Compilation or execution checks the selected CODE and the DATA it uses. Other grammatically valid records can remain in the graph, including unknown atoms. Storing an invalid call does not prevent the graph from being constructed and inspected.

<a id="pure-graph-and-execution"></a>
### 5.3. Inspection and execution

[A path or index](operators/graph.en.md#base-field-paths) can read a retained form without executing it. An operator, modifier or initializer can be inspected this way. Executing CODE applies the corresponding operation to the selected places; reading a declaration retains its description.

A primitive is stored directly as its type and value; an uninitialized primitive has a type but no value bytes. A source-graph field and a call's working place are distinct. Their update rules are described under [assignment](#assign-known).

<a id="l3-receiver"></a>
### 5.4. Selecting an operation to call

Compare `S` with `S()`. In a value position the first reads a value or reference and the second calls `S`. To use the returned value, describe the result in DATA.

A simple head is looked up by name. A composite head is evaluated as an expression. This selects both user methods and operations such as `for`, `=`, `**`, `::` and `merge`. A number or a null pointer cannot be a call target.

Before execution, L3 checks whether it supports the selected operation. An unsupported operation fails; having a machine address does not switch execution to L2.

<a id="receiver-structure-sequences"></a>
#### 5.4.1. A whole object and a field sequence

A method expecting one object receives it whole. A method expecting declarations reads the immediate fields of the supplied Structure in order. You can pass an anonymous Structure or a reference to DATA.

For example, `::` reads a signature this way. A nested model or result description occupies a single field. Each declaration keeps its parent, and initial values are computed only when needed. Modifiers read their declarations in the same way.

For instance, `import(@A @B)` reads constant declarations at the root of `A` and then of `B`, including those under modifiers. This includes Structures and named signatures. Ordinary variables stay with their source. When a name repeats, select the occurrence explicitly. This also holds for the importer's own declaration on the same level: its own `k` beside an imported `k` does not shadow it, and a bare `k` is ambiguous. The first name of a path is looked up as a bare name is; the later steps of a path read the written Structure and do not see names from its `import`.

The declarations retain their contents, targets and parents. A nested `import` passes the fields to the enclosing operation. A computed source is evaluated once when needed. A reference to an ambiguous name requires an occurrence prefix.

#### 5.4.2. An anonymous block

A standalone anonymous CODE block runs in the current activation with nested visibility. It creates no new call. In a value or retained-body position, its contents are used according to the receiving operation's rules.

```lmx
Holder:
    return: int
    anon:
        r :int 0
        ---
            q :int 4
            r := q
        return: r
```

`Holder\anon()` returns 4: the nested block updates r in the same call. A standalone empty group does nothing. A group on the left of assignment specifies multiple destination places.

<a id="receiver-args-only"></a>
### 5.5. Single declarations and type groups

The single form [`a :int 5`](LMX_semantics_guide.en.md#declarations-and-values) declares a named place requiring `int` with value `5`. The colon adjoins the type; spaces separate the name and value. `a :T b` uses a previously obtained descriptor T. In an ordinary stream, `a T b` remain three values. A declaration takes one value: in `x :int 1 2` the place `x` receives 1, and `2` remains the next value of the same list — one more field in DATA, an expression whose value nobody takes in CODE. Declaration operators are valid in DATA and CODE; in CODE they create local places of the current call.

```lmx
count :int 1
limit :int 12
```

These are direct storage fields: `Object\count` has no intermediate type step. Use this form for published fields and for a single declaration. A formal without its own default is written `arg :int`; the call contract determines actual data and ordinary filling sources. Failure to fill a required place is an error.

```lmx
Object:
    int:
        count := 1
        limit := 12
    return: int
    remaining:
        return: limit - count
```

A type group remains a dense `[2]int` under the name `int`: values are contiguous, and element names come from `address → name`. Its explicit element path is `Object\int\count`. The traversal exposes `count` and `limit` to the frame under the common visibility rules through types and modifiers. Groups of two or more variables remain grouped when each field does not need a direct published name.

```lmx
int: a b c := 1
```

The grouper separates `a`, `b` and `(c := 1)`: the value `1` belongs only to c. Two initializers may use `int: a := 1, b := 2`. Supplied arguments suppress their corresponding defaults; computed types and values materialize under the common frame-filling rules.

Ordinary `Struct:` declares a user Structure in DATA and does not turn unknown atoms into variables of type Struct. Variables holding structured values use `lmx` or typed pointers. Assignment preserves an existing place's type. Repeated declarations do not merge: once another same-name declaration appears at the same level, selection uses an explicit occurrence number.

<a id="computed-type-head"></a>
#### Computed declaration types

```lmx
Identity:
    T :lmx
    arg :T
    return: T
    identity:
        return: arg
```

T's value describes the type of arg and the result. An ordinary generic call substitutes the descriptor under the common operation-type rules. `return: T` does not mean an `lmx` result. An independent `T2 :lmx` can be declared; no `any` type is introduced. `context` separately enables context binding and requires a stated type.

```lmx
Arithmetic:
    T :lmx
    T:
        a
        b
        c
    return: T
    calculate:
        return: a * b + c
```

Here T resolves as a descriptor variable, so `T:` is a `[3]T` declaration group. It does not redeclare the user Structure referenced by T. The concrete type and dense storage are created after the required values become available in the frame.

```lmx
LikeSample:
    sample :double
    arg :type(sample)
    return: type(sample)
    identity:
        return: arg
```

A computed description preserves its source expressions and lexical bindings. Each execution produces a concrete type in the frame's local type descriptor. That descriptor is itself a Structure subject to `satisfies`; it does not automatically become a process-wide shared type.

<a id="colon-declares"></a>
#### 5.5.1. Structures and variables

In DATA `Name: tail` creates an ordinary Structure with its written content. `timeout: ms: time :int 500` gives the path `timeout\ms\time`: a single declaration inserts no `int` level. The operator `i :int 5` declares a variable; an ordinary `Model:` does not impose its type on every unknown atom inside. In CODE `i := 5` writes an existing place, while call syntax requires a callable target. A head that names nothing and holds only a loop or a `retryable` block is a [label](#transfer-labels).

```lmx
Model:
    a :int 1
Holder:
    model :@Model @Model
```

Here `Holder\model` is a pointer variable with the `Model` requirement. An ordinary nested `Model:` remains a Structure; its head alone declares no variable of type Model. Typed pointers and `lmx` provide variables for structured values.

`Struct1: Struct2` stores a reference to existing Struct2 and preserves the target’s parent; it copies no fields. `Struct1: (Struct2 a b c)` contains one anonymous group. An unresolved B in `A: B` does not become a reference merely because B is declared later; available bases and explicit paths construct forward and cyclic links.

Group boundaries remain intact:

| DATA form | Contents of A |
| --- | --- |
| `A()` | No fields |
| `A: ()` | One empty anonymous Structure |
| `A(x :int 1)` | The directly named primitive leaf `x` |
| `A: (x :int 1)` | One anonymous group containing leaf `x` |
| `A: int: x := 1, y := 2` | Group `int`, a dense `[2]int` Array |

A repeated Structure declaration, even an empty one, creates another occurrence. Once a same-named place appears on the same level, an ambiguous reference requires `(number)name`. An ordinary Structure’s name is permanently bound; a pointer variable provides a mutable target.

<a id="ordinary-var"></a>
#### 5.5.2. Names and retained bodies

`data` is an ordinary valid name. In DATA, `data(...)` retains a Structure; in CODE, it calls it. The name does not automatically denote the current call's DATA. `data := p` is valid for a mutable variable. `D\x` addresses the selected D, while [`\x`](#node-context) addresses the method's lexical environment.

```lmx
Context:
    n :int
    return: int
    put:
        return: n
    Batch(put: 7)
```

Batch retains `put: 7`; this form calls put when Batch runs as CODE. A native Thread enters the native body; an interpreted Thread lets the interpreter run the retained graph or call that native body.

In CODE, `x: j` requires a callable target x. A later `return: x` or a same-named variable in the caller does not turn it into a declaration or assignment. A value used without being declared as an explicit formal is a *free input* and follows the [ordinary binding rules](#context).

<a id="forms-declare-or-call"></a>
#### 5.5.3. Declaration, assignment and call

`x :int 5` initializes an unknown `x`, `x := 5` updates a resolved place and `f(5)` calls `f`. Inputs and locals bind to the working places of the call. The source graph gains no hidden fields.

<a id="assignment-inside-expression"></a>
## 6. Expressions and operations

An atom stream is LMX storage, an Array of pointers, and is not itself an expression. It may contain values and individual expressions. An expression relates an operation to its operands: a unary operation is a Structure with one operand, a two-sided operation with two, and the head name denotes the operator. The [grammar](LMX_grammar.en.md#expression) defines their structural spelling.

Within an expression, parentheses, short form and block form are **fully equivalent**: they group the same contents. Square brackets hold Array operations in the same structural LMX representation; their contents recursively admit every written form, including nested square brackets.

The parser identifies occurrences and nested groups. At runtime the receiving method determines which selected inputs it needs and in what role. Unused inputs remain unevaluated. This concerns arguments a method takes in a role and may leave aside: a retained body, a branch, a declared input's own default. An input declared with a value type needs its actual by the declaration: the actual is evaluated and admitted before the body runs, whether or not the body reads it. The following rules explain how evaluation of an Expression leaves the source graph intact.

<a id="grouping-and-evaluation"></a>
### 6.1. Expression grouping and demand

**Grouping** associates operations with their arguments by resolving names, applying precedence and determining dependencies between values. Each group's inner operations are processed within its own region.

The [`linear` example](LMX_semantics_guide.en.md#expression-priority) gets two answers from the same three numbers. **Precedence** determines which operation binds its operands first. **Associativity** settles the same question for a chain of operations at one precedence level. Operand boundaries and evaluation time are separate properties. A condition can skip an entire [branch](#lazy-conditional-example).

When Expression is evaluated, the grouper removes single-element wrappers: `(((1)))` yields `1`, while `(((1 2 3)))` yields `(1 2 3)`. In the second case, it stops at the multi-field group itself, retaining it as one occurrence. An empty group also remains a separate occurrence. This rule does not turn a typed Array with one element into a scalar.

A binary operator is written between one left and one right operand. `(1 + 2 + 3 + 4)` contains three consecutive binary additions. Each side can be one group or Array, whose contents the selected method consumes under its contract. Separate unary operations keep their own one-operand forms.

<a id="precedence-table"></a>
LMX precedence extends C: every operation with a C counterpart keeps that operation's relative precedence and associativity. The correspondence follows the operation's meaning: LMX `:=` matches C assignment `=`, and LMX `=` matches C equality `==`; `==` itself is not an LMX operation, and the translator refuses it. Additional LMX and user-defined operations extend this table. The principal priorities, from stronger to weaker, are:

| Family | Operations | Association |
| --- | --- | --- |
| User operators | Explicitly registered `sys.operators` forms | Highest precedence class; two-sided forms: Left |
| Place address | Prefix `@` | Before dereferencing |
| Dereferencing | Postfix `@` | Before path `\` |
| Postfix | Calls, indexing/slicing, field access, postfix updates | Left |
| Prefix | Unary `+`, `-`, `!`, `~`, updates and address operations | Right; power has the directional rule below |
| Multiplicative | `*`, `/`, `%` | Left |
| Additive | `+`, `-` | Left |
| Shift | `<<`, `>>` | Left |
| Relational | `<`, `<=`, `>`, `>=` | Left |
| Equality | `=`, `!=` | Left |
| Bitwise | `&`, then `^`, then `\|` | Left |
| Logical | `&&`, then `\|\|` | Left |
| Conditional | `? :` | Right; consume only the selected branch |
| Assignment | `:=`, `.:`, compound assignments | Right |

A modified operation retains its base operation's precedence, associativity and way of attaching to arguments. The same applies to whole and indexed operations in square brackets. Delimiters define the written structure rather than configuring an operation: commas and semicolons follow the grammar rules. LMX has no C comma operator; `=` means comparison and `:=` means assignment.

<a id="power-priority"></a>
#### 6.1.1. Power's two-sided rule

`**` has priority 131 on the common scale, with a right-hand minimum of 131. Multiplication is 110, and prefix plus/minus use argument threshold 130; the existing `!` threshold is 140. The equal power threshold on the right makes power right-associative. This applies equally to `.(depth)**` and `[**]`; `**=` stays at assignment priority.

Power follows call/index/field selection and precedes multiplication. On its left it binds more tightly than unary `+`, `-` and `~`; on its right it accepts a unary operand.

| Expression | Grouping or result |
| --- | --- |
| `-2 ** 2` | `-(2 ** 2)`, giving −4 |
| `(-2) ** 2` | 4 |
| `2 ** -2` | `2 ** (-2)`; admissibility follows the numeric type contract |
| `2 ** 3 ** 2` | `2 ** (3 ** 2)`, giving 512 |
| `2 * 3 ** 2` | 18 |
| `2 ** 3 * 4` | 32 |

The selected operation's numeric contract determines negative or fractional powers, exceptional values and conversion. Its grouping rule defines associativity separately from the numeric priority value.

#### 6.1.2. Obtain each needed value once

An operation obtains the values its contract actually needs. A needed value can come from a lower-priority operation; this creates a dependency without changing that producer's priority or operand boundary.

| Expression | Expression result | New v |
| --- | ---: | ---: |
| `1 + (v := 2) + 3` | 6 | 2 |
| `v := 2 - 3` | −1 | −1 |

Each reached operation occurrence runs once during one dynamic evaluation. Its consumer receives the retained result, not a later reread of a place that may have changed. A new invocation, iteration, condition check or explicit `sys.eval` is a new evaluation. No evaluation cache is written into the source graph. Plain reads do not search for later assignments: `v := v + 1` reads the prior v on the right, and `10 * 2 + 3` remains 23.

Logical operations retain short-circuiting: an unneeded branch is not evaluated. Neither `0 && (x := 1)` nor `1 || (x := 1)` writes x. A skipped call or user operation does not run later simply because traversal reaches its source record.

<a id="assignment-in-actual"></a>
#### 6.1.3. Assignment within an actual expression

When `v := expression` forms the entire argument, the call supplies input `v` [by name](#named-actuals). Inside a larger expression the assignment writes to `v` in the receiving call. Its value contributes to the expression without taking a separate position in the argument list.

Parentheses around one expression do not change it: `f((v := e))` is `f(v := e)`, and it is an error if `f` has no input `v`.

For f with first input x and another declared place v, `f(1 + (v := 2) + 3)` supplies one positional actual, 6, and sets that call's v to 2. A caller's separate v is unchanged. The necessary receiving places exist before these expressions need them.

A declaration executed inside an expression follows ordinary declaration and type-checking rules and yields its assigned value. The place is declared where the declaration is written, that is, in the caller: `f(1 + (v :int 2))` passes 3, and `v` with the value 2 remains the caller's and is visible after the call; a place `v` of the receiving call, if there is one, is not touched. A declaration **supplied as the actual form** is instead retained as DATA, as explained in [declaration arguments](#declaration-arguments). An ordinary `Producer()` actual remains a call.

`while` uses the surrounding activation. In `while ((c := getchar()) != EOF)`, each condition check calls getchar once, stores its result in c and compares that same result. With A, B, EOF there are three reads and two body executions, ending with c equal to EOF. `while(c := getchar() != EOF)` has a Boolean RHS: `c` receives the comparison's result, not the character; it is not the same expression.

<a id="expression-structure-parent-guard"></a>
<a id="operand-left-view"></a>
<a id="operand-prefix-method-policy"></a>
<a id="heterogeneous-user-operands"></a>
<a id="operand-right-only-opening"></a>
<a id="operand-storage"></a>
<a id="operand-receiver"></a>
### 6.2. User operations and grouping

A user operation is registered in `sys.operators`. Registration describes a unary or two-sided form, including the attachment side for a unary form. The translator uses the registered descriptions. The operators of an expression are registered and compiled before the graph that uses them is built: the builder finds them in the operator table. Registration is a separate process in a running program: a registered operator becomes part of its translator and interpreter, and after that the program builds any texts with it. While building a text, the builder only reads the ready table and neither executes nor checks anything; so a method does not serve as an operator in the text where it is itself defined. An `operatorPriority` field in DATA does not make a method an operator. User operations occupy the highest expression-precedence group; address, dereference, call and path attachment retain their structural rules.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

```lmx
operators:
    T :lmx
    T: left right
    return: T
    acceleration:
        if: left = nil
            required: right
            return: right / 2
        else:
            return: left * 2
```

This is one ordinary body with the common argument and result rules. Ordinary calls and explicitly registered operator forms may use it. Registration associates operand sides with inputs; argument names are unrestricted. Operator notation alone requires no duplicate body or signature.

The grouper selects occurrences without running them. It infers a common type from the available operands using the usual rules, including literal conversions. Which type is common to a pair is given by a table of pairs that lies beside the conversion table and is ordinary LMX data; for machine types its rows are the rules of C99. A pair without a row, such as `decimal` and `double`, has no common type, and the program writes the conversion.

<a id="when-the-translator-supplies-the-type"></a>
**When does the translator supply the type?** Suppose a method declares an input `T :lmx`. A call can always pass the type itself, by position or by name: `identity(type(x) x)`, `identity(T := type(x), x)`; an explicit pass always comes first, and nothing implicit takes its place. Where a call does not pass `T`, the expression supplies its own: the type the grouper has computed, for an ordinary call as for the sides of an operator. This is no separate mechanism — an input that a call does not pass is filled implicitly everywhere in the language — and it is done at translation. The grouper is a system function, no part of the lexical environment. `depth` is bound lexically, or written at the call by the modifier `.(d)` ([6.2.4](#operation-depth)). Registered operators know nothing of these bindings and follow their own rules, which is why they are registered separately: in an application of a registered operator form the grouper determines the common type of the supplied sides and passes it first, and the sides follow under the ordinary call rules.

Only arguments supplied to inputs of type `T`, such as `left :T`, `T: left right`, `items :[]T` or `p :@T`, determine `T`. An input of a separate type converts its argument to that type and takes no part. An omitted argument supplies no type information. If no argument fills an input of type `T`, the call writes the type itself.

Pass an explicit [operation depth](#operation-depth) as the last ordinary argument `depth := val`. Its expression is evaluated once in the original frame.

In an admitted registered form, an omitted side receives `nil` and remains unsupplied for `required`; an old value does not replace the missing side. A written numeric `0` is a supplied value. `required` retains its call-time check and its executable CODE check. No separate `isArgument` is introduced.

Unary notation adjoins its operand, while two-sided notation has spaces. For example, with the corresponding exact names registered for the body above, `` `acceleration`8 `` yields 4, `` 8`acceleration` `` yields 16, and `` 8 `acceleration` 3 `` yields 16. These are uses after registration, not a new spelling for the registration API.

<a id="expression-structural-grouping"></a>
#### 6.2.1. Expression and array boundaries

Every group is an LMX Array, whether named or anonymous; parentheses mark its boundary. During evaluation, the grouper processes expressions without rewriting the source graph:

1. Resolve visible names and paths in their context. An lmx denoting an operator uses its admitted template, priority and argument roles.
2. The internal operations of an lmx Array used as a value are grouped within their own region. They do not capture adjacent occurrences of the outer expression.
3. When S1 and S2 denote data, the space between them in `1 + 2 + S1 S2 + 4` separates two expressions; the other spaces in this spelling remain inside those expressions.

   For `S1: 3` and `S2: 5`, their results form two elements of the same LMX group, `(6 9)`. Operators inside S1 or S2 do not join the expressions.
4. A computed lmx is obtained once and follows the same grouping rule. Retain completed effects; returning the reference does not itself consume its contents.
5. Single-element wrappers are removed until an atom or an empty or multi-field group is reached: `(((1)))` yields `1`, while `(((1 2 3)))` yields `(1 2 3)`. The remaining group's elements do not become separate outer arguments.

   The selected method determines whether to obtain a value, select a place, read fields or retain an expression; TYPE, DATA, WHOLE and whole-source contracts still apply.

For `S: 2 + 3`, `10 * S` groups as `10 * (2 + 3)` and yields 50. Likewise, `1 + 2 + S + 4` yields 12. The boundary of S protects the internal addition from the outer multiplication's priority.

In a separate graph fragment, S1 may store an incomplete expression:

```lmx
S1: 3 +
S2: 5
```

The graph itself is valid. When evaluating `1 + 2 + S1 S2 + 4`, the expression on the left requires a numeric value from S1, but its internal `+` has no right operand. The error belongs to that numeric use. S2 belongs to the second expression and cannot complete the contents of S1. Calls independent of S1 use this graph under their ordinary rules.

After inner operations are processed, `(a b c) op (d e f)` presents one group per side. The selected operation consumes each group under its own contract. To pass Structure S itself as a pointer, use `@S`.

Statically known expressions can be analyzed before execution. If an argument's role depends on a computed lmx, analysis continues after obtaining that value. The producer runs on demand and is not called in an unused branch.

<a id="expression-notation"></a>
#### 6.2.2. `linear`

`linear` evaluates the expression left to right at its own level, without priority comparisons. Each nested group's contents are processed within their own region; single-element wrappers simplify under the common rule. Side count, argument roles and short-circuit behavior still belong to the selected operations.

```lmx
int:
    normal := 2 + 3 * 4, sequential := linear(2 + 3 * 4)
```

The values are 14 and 20 respectively. This is a change in grouping order, not a source-graph rewrite.

![Ordinary precedence gives multiplication priority. linear starts with addition.](figures/LMX_semantics-linear.en.svg)

<a id="prepared-operands"></a>
<a id="raw-operands"></a>
<a id="expression-eval"></a>
#### 6.2.3. When arguments are evaluated

**Grouping selects arguments. The operation performs the calculation.** In `2 + 3 * 4`, for example, the grouper selects `3` and `4` for multiplication. In a numeric initializer the graph builder can apply both built-in operations and store `14`. Replacing `4` with a variable makes the result depend on its value in the frame.

At runtime the method determines each argument’s role. It obtains a VALUE once on demand, selects a destination for PLACE and reads data or declarations for DATA. To execute a retained body the method uses the common evaluator `sys.eval`. This leaves the other arguments unevaluated.

A square group is first typed as any expression is: like `10` or `[1 2 3]`, it has no type of its own until the [ordinary rules](#operand-receiver) give it one. The receiving input then decides what it brings. An input `@:` receives a Structure holding the written expression, and the method runs it by calling that input. An input `[]int` receives the values.

Reading a template or signature as DATA does not execute bodies, initializers or conversions. For example, `x :int f()` describes an int input without calling f. Checking with `satisfies` is a separate operation: it runs any `test` under the [type-checking rules](#admission).

Grouping and reference transport retain the original `{type value}` records, their identities, types and parent. Array elements retain their ordinary representation; `[]@` and lmx remain distinct types.

<a id="operation-depth"></a>
#### 6.2.4. Depth modifier

**Depth belongs to one operation or call.** In `1 + .(2) myFunc(a b)` it goes to `myFunc`. This is equivalent to `1 + myFunc(a b, depth := 2)`. The addition is unchanged. A method without a `depth` input rejects this call.

The modifier `.(expression)` supplies an integer to the operation or method directly after it. In `a .(d + 1)+ b` it applies to addition, and in `a .(2)[*] b` to the matrix operation. Its expression is evaluated once on demand and skipped in an unused branch.

When supplied to an [operator](#expression-structure-parent-guard), `depth := n` is the last argument. The modifier creates no frame variable. A registered operator takes its depth only from the modifier `.(d)`: a visible name `depth` does not change its traversal. An ordinary call binds `depth` lexically ([6.2](#when-the-translator-supplies-the-type)).

For standard elementwise traversal, called **Map**, depth counts the Array’s traversed axes. Its total number of axes is its **rank**. On a rank-K Array, 0 selects all K axes; positive d selects the first d axes and supplies a cell of rank K − d. This traversal rejects d greater than K and negative depth. A custom method can give a negative int its own meaning without selecting standard Map; traversal restrictions do not apply to the integer value itself or to a stored graph record.

On a matrix, depth 1 supplies rows, while 2 or 0 supplies individual elements. The selected base method receives each cell without another automatic Map: scalar addition cannot accept a whole row without an appropriate contract. A row method can explicitly perform further Array operations in its body. Steps between separate graph objects do not count as axes of one Array.

An absent modifier retains the selected method’s default. For elementwise arithmetic it agrees with depth 0, while a whole-Array operation distinguishes them: `A [*] B` receives whole matrices; `A .(0)[*] B` first selects elements and requires a base contract admitting them. Reductions and methods reading TYPE, DATA or retained material also keep their own defaults.

The traversed axis extents of Arrays must match; the receiving method checks the remaining cell shapes. Original scalars add no axes and can be repeated during traversal. `$x` or `$(expression)` holds an argument whole: it is obtained once without copying and is not split by this outer traversal. The full [depth contract](../docs/spec/OPERATOR_DEPTH.en.md) describes these combinations and result assembly.

### 6.3. Looking up an operation priority

<a id="expression-priority"></a>
`sys.priority(name)` accepts one LMX string and returns the ready priority of the available built-in or structurally discovered user operation. Its signature can be described as `PrioritySignature :: (name :[]char; return: int)`. The source call uses `sys.priority`. Declaring that signature creates no implementation.

To find the operation, the method compares the supplied string's length and bytes. Thus `"+"` denotes ordinary addition, while a string containing backtick-plus-backtick supplies a different key. Two equal strings give the same answer even when stored at different addresses. Unary or postfix use in the surrounding expression does not by itself change the priority returned for that key.

Lookup uses the same visibility and ready operation descriptions as expression analysis. `sys.priority(sys.name(foo))` reads the priority of the accessible operation foo without calling it, evaluating operands or changing definitions. An unknown, ambiguous or unsuitable target produces ordinary diagnostics. Static and runtime string lookup have the same semantics.

<a id="operand-observations"></a>

<a id="array-expression-revision"></a>
<a id="array-operations"></a>
### 6.4. Array operations

Ordinary expressions on arrays (Array) apply scalar operations element by element. The array contracts for `a * b + e`, comparison `=` and assignment `:=` each apply. [Matrix multiplication](#matrix-operations) has its own form `A [*] B`. The form `A [*: ()] B` builds an outer product.

For [slice assignment](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values) with `.:`, the destination shape is fixed. Align the source axes from the right. Each source extent must match the corresponding destination extent or be one. Applying one value at several positions is called **broadcasting**.

In the [slice fill example](LMX_semantics_guide.en.md#slice-broadcasting-example), one element fills three positions. Reversing the write gives a source extent of 3 and a destination extent of 1. The `.:` operator rejects the write even if all three values are equal.

The **shape** gives the extent of each axis. It follows from the array type and the way the array is accessed. A [slice of a scientific array](reading/scientific-arrays.en.md#reading-example-scientific-arrays-slice) illustrates the extents of a selected region.

A **reduction** combines values along an axis. In an indexed operation `i:j` pairs axes and specifies a reduction. The default for multiplication is summation. The form `[+: axis:]` sums along the axis and `[*: axis:]` multiplies along it. The operations `[/]` and `[\]` solve matrix equations. Indexed division has a separate form.

In the [slice notation](LMX_grammar.en.md#array-slices) `source[start:stop:step]`, start and stop refer to the order of traversal. **The step determines the direction. The start bound is inclusive and the stop bound is exclusive. Omitting a bound leaves that side unrestricted.**

Indices increase with a positive step and decrease with a negative one. With no start bound, a forward slice therefore begins at the first element and a reverse slice at the last. The default step is `1`. A step of zero is invalid.

A negative bound always counts from the last element of the array. For example, `source[::-1]` visits the entire array in reverse. In `source[:-1:-1]` the stop bound `-1` identifies the very element where traversal would begin. Since the stop element is excluded, the slice is empty.

Reading a slice (VALUE) copies the selected elements into a new Array. A standalone View is an ordinary Array whose system parent specifies its source and access context. Axis maps and numerical options are ordinary Structures and method references.

`fuse` receives the source form without evaluating it first. Its contract guarantees supported scalar-evaluation (Scalar) and elementwise-application (Map) plans with a fresh result. Other plan classes need an explicit supporting contract.

`map`, `mapMany`, `filter`, `foldl`, `scanl`, `zip`, `zipWith`, `bind`, `traverse`, `groupBy`, and `transpose` work with dense Arrays and Structures through common access. Supplied callbacks run sequentially from left to right in one Message. Defaults, effects, and failures keep their order. `scanl` returns the seed and every accumulated value; a numeric inclusive scan has its own selected contract. Numeric reductions and optimizations preserve their declared observables.

The sequence family also includes `range`, `slice`, `reverse`, `concat`, `compress`, `any`, `all`, `index`, `count`, `replaceRange`, `splice`, `append`, `insert`, and `deleteAt`, together with `select`, `omit`, `reorder`, and `project`. `replaceRange` returns the changed target; `splice` returns the removed elements in a separate shallow container. Text replacement has a separate result contract. These operations need no new container kind or implicit conversion to an Array. Their contracts appear in [the method catalog](#functional-receivers).

<a id="whole-indexed-square-operations"></a>
#### 6.4.1. Axis lists in square operations

A square operation distinguishes an absent axis list from an explicitly empty list `()`. Absence retains the method’s default; `()` explicitly specifies no linked axes.

| Form | Axis list | Action |
| --- | --- | --- |
| `A [*] B` | Absent | Ordinary matrix multiplication |
| `A [*: -> 1 0] B` | Absent | The same multiplication with output axes permuted |
| `A [*: ()] B` | Explicitly empty | Outer product |
| `A [*: 1:0] B` | Present | Indexed product with summation |
| `A [/] B` | Absent | Whole-Array right solve |
| `A [/: 0=0] B` | Present | Indexed division under its selected contract |
| `[+: 1:]A` or `[*: 1:]A` | Present | Sum or product along axis 1 |

Axes are numbered from zero. `1:0` links the left Array’s axis 1 to the right Array’s axis 0 and reduces results over their shared coordinate. An explicit `reduce := min` parameter selects minimum instead of the product’s default summation. `0=0` retains the shared coordinate in the result, while `-> 1 0` swaps two output axes. Options and output permutation alone do not create an axis list. Unary `[*: -> ...]A` uses its own geometry contract.

Bracket notation and the explicit method form `` `[]` `` follow the common method and argument selection rules. Backticks belong to the exact name: its bytes are `60 5B 5D 60`. The exact name `` `[*: 1:0]` `` denotes one complete key, rather than a parameterized operation. A depth modifier supplies a parameter without changing the base method’s name. A Structure backed by `[]@` participates through its actual element types; a returned Array occupies one argument position.

<a id="matrix-operations"></a>
#### 6.4.2. Matrix operations

Square operations act on a whole matrix. Elementwise operations omit the brackets: `A * B` multiplies elements, while `A [*] B` computes a matrix product.

| Form | Action |
| --- | --- |
| `A [+] B`, `A [-] B`, `[-]A` | Addition, subtraction, negation |
| `A [*] B` | Vector, matrix or batch product |
| `A [\] B` | Find X such that `A X = B` |
| `A [/] B` | Find X such that `X B = A` |
| `A [**] p` | Raise a square matrix to the integer power p |
| `A [=] B`, `A [!=] B` | Compare whole matrices, returning one Boolean value |

In a batch product, the last two axes describe a matrix and the preceding axes describe a collection of matrices. The batch-axis sizes of both inputs must match.

For `A [\] B`, A must be square and nonsingular; for `A [/] B`, this requirement applies to B. Other problems explicitly select `leastSquares` or `pinv`.

The following methods belong to `math.linear`: for example, `inv(A)` means `math.linear\inv(A)` when that name is in scope.

| Methods | Action |
| --- | --- |
| `inv` | Matrix inverse |
| `transpose`, `adjoint` | Transpose without and with conjugation |
| `det`, `slogdet`, `trace` | Determinant; its sign or phase and log magnitude; trace |
| `rank`, `norm`, `cond` | Matrix rank, norm, condition number |
| `lu`, `qr`, `cholesky` | LU, QR and Cholesky factorizations |
| `eig`, `svd`, `schur` | Eigenvalues and eigenvectors; SVD; Schur decomposition |
| `pinv`, `nullspace` | Pseudoinverse; null-space basis |
| `leastSquares` | Least-squares solution |
| `kron` | Kronecker product |
| `exp`, `log`, `sqrt`, `sin`, `cos` | Matrix functions |

This lists all 8 square operations and 24 `math.linear` methods. Here `rank` means matrix rank, not the number of Array axes. `norm` defaults to Frobenius and `cond` to `order := 2`; `slogdet` returns `sign` and `logAbsDet`. Matrix `exp`, `log`, `sqrt`, `sin` and `cos` act on the whole matrix.

To solve again using existing factors, select a result profile that defines `factors\solve(...)`. Result layouts, supported dimensions, numerical options and failures are specified in the [complete matrix contracts](../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts).

<a id="matrix-depth-example"></a>
##### Example. Whole matrices, rows and elements

The same input matrices produce different results depending on the operation and depth:

```lmx
FlatDepth:
    return: @
    run:
        throws: copy(@`[*]`\throws) copy(@`*`\throws)
        [2][2]int:
            a := [1 2 3 4], b := [5 6 7 8]
        return: (a [*] b, a .(1)[*] b, a * b)
```

`FlatDepth\run()` returns a group of three results. The table lists each result's elements in row order:

| Expression | Shape | Elements |
| --- | --- | --- |
| `a [*] b` | 2 × 2 | `[19 22 43 50]` |
| `a .(1)[*] b` | 2 | `[17 53]` |
| `a * b` | 2 × 2 | `[5 12 21 32]` |

In the first case, for example, element 19 is `1 * 5 + 2 * 7`. At `depth = 1`, the method receives pairs of rows: the first gives `1 * 5 + 2 * 6 = 17`. Ordinary `*` multiplies elements at matching coordinates. [Source example](../docs/spec/examples/array_expressions/flat_depth.lm3).

![Matrix multiplication uses a column from the second matrix. Depth 1 pairs rows. Elementwise multiplication takes two numbers.](figures/LMX_semantics-matrix.en.svg)

<a id="matrix-power-example"></a>
##### Example. Integer matrix powers

`[**]` applies matrix multiplication to a square matrix. Power zero produces the identity matrix:

```lmx
MatrixPowerValues:
    return: @
    run:
        throws: copy(@`[**]`\throws)
        a :[2][2]int [2 1 0 3]
        return: (a [**] 0, a [**] 1, a [**] 2, a [**] 3, a [**] 5)
```

`MatrixPowerValues\run()` returns five matrices of shape 2 × 2:

| Power | Elements in row order |
| --- | --- |
| 0 | `[1 0 0 1]` |
| 1 | `[2 1 0 3]` |
| 2 | `[4 5 0 9]` |
| 3 | `[8 19 0 27]` |
| 5 | `[32 211 0 243]` |

Each result is a separate Array, including power 1; the original `a` is preserved. The [integer-power examples](../docs/spec/examples/array_expressions/integer_matrix_power.lm3) also cover a negative exponent and an empty matrix.

This suggests a check using [coordinate transforms](reading/vectors-transforms.en.md#reading-content). If a matrix describes a rotation, its square should rotate a point twice. Squaring the entries individually is a different operation. The [linear algebra library](operators/math-linear.en.md) has dedicated matrix and vector methods.

<a id="mathematics"></a>
### 6.5. Numeric operations and contexts

Numeric types and operations are selected through ordinary constructors, descriptions, and callable values. An operator takes the type of its expression, and its implementation is chosen by that type; for types that C does not have, such as `real` and `decimal`, these are library methods. The chosen implementation gives the type of the result. The power follows the same rule as every other operator. They include machine integers and floating-point types, `bigint`, `real`, and `decimal`; this is not a closed list of all possible language types. A backend library is an implementation choice, while the source contract defines range, precision, rounding, and conversion behavior.

An explicitly pure expression profile accepts only operations declared pure. General expressions also admit reached assignments and effectful calls. The selected method contract defines purity for arithmetic, `sqrt`, `sin`, `cos`, `pow`, `abs`, `gcd`, and rounding. An effectful method retains its effects inside an Expression. L3 itself permits effects and does not derive authority from the level number.

A high-level wrapper for a low-level routine defines ownership, borrow duration, null policy, bounds, element types, mutation, failures, and result. Raw machine interfaces remain on the L2 side. Numeric providers normally own backend initialization and release; user numeric code works through the declared value operations.

A `real` context can state precision, rounding, status, traps, and required exactness. A `decimal` context additionally specifies exponent limits and quantization. Context is explicitly reachable data or fixed profile configuration, with method names chosen by that profile. A deterministic profile excludes unspecified platform settings.

Arrays reuse these same scalar operations and contexts. Vectorization and tensor processing preserve the chosen meaning of addition and other operations. The basic numeric surface includes arithmetic, Boolean operations, comparisons, the extended numeric families, explicit conversions, selected pure functions, and numeric Arrays; it does not automatically expose every C-library routine.

<a id="callables"></a>
## 7. Callable Structures, signatures and arguments

<a id="execution"></a>
Calling selects an ordinary Structure and executes its body. The selected Structure is CODE; its actual parent supplies DATA. This single relationship determines the input declarations and the result description. Neither a name, a pointer nor an alternate route through the graph substitutes a different parent.

A **signature** describes ordered input requirements and an optional result requirement. It is a condition on a callable value, not an implementation. A **formal** is an input declared by the target; an **actual** is the material supplied by a particular call.

### 7.1. What is visible at a call

<a id="declaration-visibility"></a>
A declaration introduces a name; a use does not. In the graph a declaration is seen in all directions. During execution, a CODE local becomes visible when its declaring method is reached, including a const local. It remains available in its scope and to a lexically nested call while the owning frame is active. A nested call’s own same-named declaration shadows it. Preparation does not expose a future CODE local or run its initializer early.

Distinct same-name declarations retain separate places in DATA and CODE. A frame reference, path step, call target or named actual uses `(i)name` when more than one declaration of that name is applicable. A nested declaration can shadow an outer one. Executing one original declaration again is ordinary repeated execution.

With DATA `int: a b`, CODE `fresh :int 5` introduces a separate local fresh. With DATA `x :int 3`, reaching CODE `x :int touch()` creates a second place at the same frame level; `(0)x` and `(1)x` then select different places, while bare x is ambiguous. `return: int` describes the result type. Single same-named graph fields are selected by `S\(i)x`; paths retain a group head only where that group is actually written.

A method described earlier in DATA can use a later sibling after that DATA has been completed before the method's execution. It does not make a future CODE local available before its declaration is reached.

<a id="reference-atoms"></a>
In the graph a name is seen in all directions: a direct reference atom may name a declaration written above it or below it. The compilation of calls works by its own rules, convenient for C: a local is visible from its declaration on, and an operator may give visibility in its own way, as `catch` does. An explicit path starting from an already available object can reach a later field of that object; the path's first segment must already be available.

<a id="method-parts"></a>
### 7.2. One executable Structure and its DATA

A **callable** is an ordinary Structure selected for execution. The call executes the selected C's own body as CODE. Its actual `parent(C)` supplies DATA: input places, their requirements and defaults, and any result description. A bare name and an explicit path to the same C use the same DATA, as shown in [DATA traversal](#data-root-declaration-execution).

A named positional signature is a separate requirement. It describes the contract a callable reference must meet; it creates no implementation and cannot replace the selected callable's actual DATA.

Call preparation reads root DATA declarations under the usual namespace and explicit field-stream rules. A [ready value](#primitive-declaration-is-the-element) comes directly from the graph. If the graph holds an expression with a variable, a call or a user-defined operator, the method evaluates it only when the initial value is needed.

Each call has its own CODE locals. A free name may select an already reached place in an active lexical DATA or CODE owner; no hidden snapshot of locals is created. The source graph stays intact. The selected occurrence keeps its identity, physical parent and lexical scope regardless of the path used to reach it or the address of a shared native function.

A pointer variable calls its stored target. Two pointers holding the same C address use the same parent, however their values were obtained. Copy retains that original target and parent. Merge constructs copied graph records with corresponding parent links through its common map. Collecting a method pointer into another container does not itself reparent the method.

<a id="graph-data-and-call-validation"></a>
#### 7.2.1. Stored fields and the DATA of a call

One Structure can store several same-name fields and supply several input places to a call. A graph path follows the written head. A name in the frame selects a visible place under the common rules:

```lmx
Model:
    x :int 5
    x :int 8
    return: int
    read:
        return: (1)x
```

| Operation | Result |
| --- | --- |
| `Model\(1)int\x` | Read 8 from `x` in the second occurrence of `int`. |
| `Model\read(5,8)` | Supply two values by position and return 8. |
| `Model\read((0)x := 5, (1)x := 8)` | Supply both values to explicitly selected named positions. |

In the body, `return: x` would be ambiguous. In `Model\read(x := 5)`, the receiving name is ambiguous. Using `(0)x := …` twice is duplicate supply to one position. Likewise, `a :int 1` and `a :int 2` declare distinct places, and a later `(1)a := 9` writes to the selected place.

<a id="call-receivers"></a>
<a id="structural-call"></a>
#### 7.2.2. Call forms

| Form | What executes | Explicit actual material |
| --- | --- | --- |
| `call(@C)` | C itself | None |
| `call(@A @C)` | C itself | A's supplied argument material |
| `C()` | C itself | Empty actual sequence |
| `C(args)` | C itself | Written actual sequence |

Each ordinary form uses C's actual parent. Here A and C name known Structures and @ passes them whole. A pointer variable already containing the address is supplied by its value, without an added @.

call has two parameter names: code selects the executable target, and args supplies its actual arguments. The corresponding named forms are `call(code := @C)` and `call(args := @A, code := @C)`. Input declarations still come from C's actual parent; args supplies only the material used to fill them. Named elements of that material are matched to the target's inputs in the ordinary way.

A call selects one target, creates its own input places and CODE locals, binds arguments and applies the [execution mode rules](#admission). The same applies to `test`, converters and explicitly selected `catch` handlers.

The following example combines two DATA definitions with three subsequent CODE calls:

```lmx
Counter:
    steps :int 0

Step:
    x :int 5
    add:
        Counter\steps := Counter\steps + x

Step\add()
Step\add(x := 2)
call(@(Step\add))
```

These three independent calls leave Counter's steps equal to 12: they use 5, 2 and 5. Between these calls the preceding Step DATA activation has ended, so the later call starts from its ordinary source. `Step()` would execute Step itself. It would not select add automatically.

A whole-value read of a callable invokes nothing. An explicit path reads the selected field, including the record of a computed declaration, without executing it. A bare input x in an active call reads the selected logical place; `D\x` addresses the original graph. Equal initial values do not make those the same place.

<a id="data-root-declaration-execution"></a>
#### 7.2.3. Declarations under modifiers and explicit paths

DATA traversal discovers declarations at their lexical level. A modifier such as `const`, `context`, `required`, `immutable` or `independent` preserves the root declaration meaning of the item it modifies, while its own written node remains in the graph. This visibility does not change the declared Structure's actual parent or the DATA of its calls.

Consider the DATA fragment:

```lmx
D:
    return: int
    const:
        Inner(return: 7)
    Call(return: Inner())
```

The later Call can find Inner by its bare name, but it cannot obtain a result from `Inner()`. Inner's actual parent is const, which has no result description. The `return: int` in D describes the result of Call, its direct child; it does not apply to Inner through the intervening node.

| Access inside Call, with its result consumed | Outcome |
| --- | --- |
| `Inner()` | Find Inner by name. No result can be obtained: its parent const has no result description. |
| `D\Inner()` | Fail field selection: D has no direct physical Inner field. |
| `D\const\Inner()` | Find the same Inner by path; no result is available for the same reason. |

A pointer call to that Inner and `call(@(D\const\Inner))` use the same actual parent and cannot supply a result either. The failure occurs before Inner's body runs. Obtaining or storing its address never changes its parent.

Without const, Inner is a direct child of D. Its DATA then contains `return: int`, so `D\Call()` can obtain 7 from `Inner()`. The declared name is permanently bound in the frame in both versions. Frame modifiers do not apply to direct graph access through `\`. [The guide](LMX_semantics_guide.en.md#data-name-and-explicit-path) shows both complete forms.

Preparing declarations does not run all stored operations. `import`, `copy` and `merge` use their source-argument contracts when reached by the consuming operation. An explicit source call is then evaluated when needed; inspecting a path, preparing a namespace or reading a signature does not execute it early.

### 7.3. State used by a call

Each call has its own **call frame** with places for parameters and local variables. When [one definition runs twice](LMX_semantics_guide.en.md#data-and-local-state), both calls read the same [Frame in the source text](#source-frame). Each keeps its local variables in its own call frame.

The [frame model](#retained-data-frame) distinguishes an owned input place from the place of an outer lexical variable. An omitted input may obtain its value from an active frame. Writing the input leaves the source place unchanged.

A signature describes input requirements; it does not execute their declarations as a body. `x :int compute()` contributes the int requirement, with a retained default, but reading the signature does not run compute. A nonprimitive formal uses a reference requirement such as `p :@Model` and ordinary admission; transport itself performs neither an implicit merge nor C aggregate copying.

<a id="removed-builtins"></a>
Call forms express these relationships directly: data is an ordinary user name, `\` denotes the executing method’s lexical scope, and call accepts a target and optional actual material. A callable is defined by an ordinary Structure, while `::` declares a named contract for its type.

<a id="fn-signature"></a>
### 7.4. Named positional signatures

A **signature** describes the arguments a callable accepts and the result it returns. It records the number, order and complete type requirements of its inputs. The `return` field specifies the result requirement; without it, the signature describes a procedure—a call with no returned value.

The operator `Name :: description` declares a constant name for a signature. The left side supplies the new name, in the NAME role. The right side supplies one description, read as data in the DATA role. A signature is **named** because the description can be referred to by name, and **positional** because inputs are matched in order: first to first, second to second.

In the following three examples, the description is written directly to the right of `::`. Parentheses collect its declarations into one group, and semicolons close the short forms of those declarations:

<a id="signature-description-consumption"></a>
```lmx
SumSignature :: (int: α β; return: int)
SameSignature :: (int: first := 7, second := computeDefault(); return: int)
WithHelper :: (x :int computeDefault(); Helper(internal :int 3), return: int)
```

SumSignature and SameSignature have the same signature type: two int inputs and an int result. The names α, β and first, second may differ, as may the written defaults. Matching depends on the type requirements and their order. All parts of an Array, pointer or qualified type requirement are preserved.

The Greek letters here are ordinary names: code admits those that have no Latin look-alike ([grammar, 1.2](LMX_grammar.en.md#identifiers)).

Reading a description extracts requirements from its declarations. For example, `x :int computeDefault()` describes one int input, while the computeDefault call remains unexecuted in the source description. WithHelper also has one int input and an int result: Helper is a nested Structure definition, so its internal field does not become an input of this signature.

**Fourth example: a description in a separate Structure.** This is another way to write the first example:

```lmx
SumData:
    int: α β
    return: int

SumSignature :: @SumData
```

Here `@SumData` passes a reference to the whole Structure containing the description: two int inputs and an int result. The description can be written directly in a group, as in the first three examples, or passed by reference, as in the fourth. If the right operand is already a signature, its input and result contract is used.

Like other binary operations, `::` has one right operand. If A and B denote ordinary data, `Name :: A B` contains two expressions: `Name :: A` and a separate B. When A is a suitable description, the first expression correctly declares a signature from A. Several declarations can be written as one description by placing them in a group, as in the first three examples.

A signature can also be built from types alone with the `->` constructor: input types come first, and the final type describes the result. The arrow's right operand contains one type or a group of types:

```lmx
f :: (int -> (int int))
g :: int -> (int int)
h :: int -> int
```

Both f and g have two int inputs and an int result: the int on the left supplies the first input, and the `(int int)` group supplies the second input and the result. The signature h has one int input and an int result. The arrow has addition priority, which is higher than the assignment priority of `::`. In g, the whole constructor therefore groups to the right of `::`, just as it does in the explicitly grouped spelling f.

A signature can constrain a callable pointer:

```lmx
SumContext:
    int: α β
    return: int
    sum:
        return: α + β

sumPtr :@SumSignature @(SumContext\sum)
```

`sumPtr(2 3)` calls SumContext\sum and yields 5. SumSignature describes its input and result requirements; execution uses the body of the method that sumPtr points to. Defaults, argument requiredness, `context` permissions and declared failures also belong to that method. Using the signature preserves its ordinary execution behavior.

<a id="fn-satisfies"></a>
### 7.5. Matching a signature

To check a callable Structure C against a signature, `satisfies` reads its input and result declarations from the actual `parent(C)`. It then compares input count and order, their type requirements, and the presence and type of the result. An optional or defaulted input still occupies its position. The comparison includes complete LMX requirements, such as reference targets, Array elements and result structure, rather than only machine-value size or a type tag.

Names, initializer values and body trees are not signature match criteria. Positions are not rearranged by names. The fact that a particular call could convert actual values does not permit skipping or permuting declared signature positions. Hidden native arguments, external names and CODE locals are not additional explicit inputs.

After `T :lmx`, `context: x :T` occupies an ordinary input position in DATA. A signature or partial call preserves the type expression and its environment. Substitution supplies the type required for `x`.

A structural model specifies field names and types. With a Consumer, `satisfies` checks the fields that Consumer uses; without one, the model supplies the requirements. A `return` field or a name ending in Signature does not turn a model into a positional signature. For example, an input-and-result model can be written as follows:

```lmx
PrioritiesTemplate:
    name :[]char
    return: int

Priorities:
    name :[]char
    return: int
    lookup:
        return: sys.priority(name)

PrioritySignature :: @PrioritiesTemplate
priorities_data :@PrioritiesTemplate @Priorities
priority_fn :@PrioritySignature @(Priorities\lookup)
```

The structural template requires no lookup field. When checking the full Priorities with a Consumer, the fields used by that Consumer are checked. PrioritySignature compares the callable's ordered input and result types; its inputs belong to its parent, not to fields physically inside lookup. A merge composition preserves the copied method's corresponding parent through its shared map without executing lookup when reading the source.

<a id="fn-public-labels"></a>
#### 7.5.1. The names of a signature are ignored

From the description given to `::` only the types are taken, in their order, as if it were a list of types. The names written there are ignored entirely, as in C; nested Structures are ignored too. A call through a pointer therefore passes its arguments by position.

```lmx
SelectSignature :: (count :int; text :[]char; return: int)

First:
    n :int
    s :[]char
    return: int
    select:
        return: n

chosen :@SelectSignature @(First\select)
```

`chosen(3 "x")` gives `n` the value `3` and `s` the string, and the method returns `3`. The names `count` and `text` tell a reader what the positions mean and take no part in the call: `chosen(text := "x", count := 3)` is refused, because a call through a pointer has no names to match an argument by. A direct call uses the names of `First`: `First\select(s := "x", n := 3)`. See also [adding two numbers through a signature](LMX_semantics_guide.en.md#fn-signature).

Swapping the types in `First` would break the match. The signature requires `int` first, then `[]char`. For two inputs of type `int`, swapping the names preserves compatibility. The first position still maps to the first, the second to the second.

After explicit arguments have been supplied, [omitted inputs](#binding-autofill) follow the method’s own names and rules. For example, if a template specifies a default of `1` and the method specifies `2`, the method keeps its `2`. An omitted required input can still cause the call to fail.

Signature matching leaves the method’s required inputs, `throws` and execution policy intact. Interface compatibility alone establishes neither algorithmic equivalence nor the validity of every future call.

<a id="fn-forms-equivalent"></a>
#### 7.5.2. Describing the same signature in two forms

A DATA description and a type-token description produce the same kind of signature value. That signature can be stored, passed, returned, checked with `satisfies`, inspected and used to construct **adapters**, callables that arrange a call to another target, for example by binding some arguments in advance. Moving between these description forms requires no signature conversion.

Compatibility compares input count, order, full input requirements, result presence, and full result requirement. Formal labels, defaults, requiredness, throws, and body do not become signature identity. Names inside a structural input model still belong to that model's requirement.

The names in a signature are ignored: a target with other names matches by position; synthetic p0-style names are presentation only. Describing either signature does not execute it. A signature match supplies no template defaults to the actual candidate.

<a id="signature-arrow"></a>
The canonical type-token constructor is `->`. Its operand form takes one left TYPE and one right occurrence. `A0 -> (A1 R)` reads the left type followed by that group's types: inputs A0, A1, then result R. `A -> R` has one input. `A -> (B -> C)` has one A input and a callable result B→C; that nested signature stays one TYPE.

The ordinary method projection takes one token sequence: `` `->`(tokens := (A0 A1 R)) ``. A nullary form is `` `->`(tokens := (R)) `` or `Nullary :: (return: R)`. The helper `` FxToTypes\`->`(inputs := inputTypes, result := resultType) `` accepts its separate input sequence and result under the same builder contract.

`Name :: DATA` declares a named signature. `signature(@C)` obtains a description of callable Structure C, passed whole by reference. `type(x)` returns the `lmx` value in the `type` field of variable `x`. For an Array it preserves all constraints of the declared type. The `satisfies` check can also admit distinct compatible types.

<a id="signature-grouping"></a>
```lmx
f :: (int -> (int int))
fFlat :: int -> (int int)
f3 :: int -> (int int int)
fNested :: int -> (int -> int)
f0 :: (return: int)
```

These independent declarations describe two int inputs for f and fFlat, three for f3, one input and a callable result for fNested, and no input for f0. The assignment priority of `::` is weaker than the addition priority of `->`, so the outer parentheses in fFlat are optional. The DATA declaration does not run formal initializers.

| Right-hand form | Meaning |
| --- | --- |
| `int -> int` | One input and one result type. |
| `int -> (int int)` | The one group supplies another input and the result. |
| `int -> (int -> int)` | The grouped expression supplies one callable result TYPE. |
| `int -> int int` | Only the first right TYPE belongs to this operator application; the trailing int is outside. |
| `int -> ()` | The present empty group supplies no final result TYPE; this is not the nullary form. |
| `int -> ((int int))` | The nested group is not recursively flattened into types; ordinary TYPE admission applies. |

The grouper first selects the written occurrences; the constructor then reads the resulting group as a list of type requirements. Argument boundaries remain intact. The requirements include nested models, pointer types, fixed Array extents, axis order and nested signatures.

An input can contribute its requirement T even when it has no value yet. Construction returns the canonical signature TypeRef: a reference to the complete signature description. The void type means no result. It differs from the universal pointer type `@`, an absent pointer value and an explicitly stored null pointer.

<a id="named-actuals"></a>
### 7.6. Resolve the target, then supply its arguments

<a id="declaration-selection"></a>
A call first resolves its explicitly named or referenced target under ordinary visibility. An ambiguous target name needs an occurrence prefix, as in `S\(1)func()`. Argument count and types do not choose among same-name targets. Native variants belong to the selected target and determine how it executes.

Variable declarations in the target DATA order its own inputs. Nested Structure definitions add no inputs.

**Argument names are optional as long as arguments follow declaration order. Once an argument breaks that order, all remaining arguments in the call must be named.** Unnamed arguments fill successive inputs starting with the first. Naming the next input preserves the order. Skipping an input breaks it.

Suppose `f` declares inputs `a`, `b`, `c` in that order. The call `f(a := 1, 2, 3)` fills them in order. The call `f(b := 2, a := 1, c := 3)` starts with the second input. Even though only one input is left at the end, the last argument still needs `c :=`.

A direct call uses a name from the method declaration; a call through a pointer passes by position only ([7.5.1](#fn-public-labels)). With repeated names, `(i)a := value` specifies the occurrence. Positional arguments remain available under the ordering rule above.

If the first input of `f` is `a`, the call `f(1, a := 2)` fails. The positional argument already supplies `1` to `a`, and the named argument tries to supply `2` to the same input. An unknown label or an extra argument also causes an error.

In `f(a := a(5))` the inner call `a(5)` runs once and supplies its result to input `a`. Matching names alone have no effect. An argument written as `a(5)` or `a: 5` supplies the call result by position.

<a id="whole-arguments"></a>
#### 7.6.1. Grouping actual arguments

A call supplies no actuals or one ordered Array of actual occurrences. The grouper processes each actual expression within its own region and removes single-element wrappers. Empty and multi-field groups remain separate arguments. An lmx operator follows its template; an lmx used as a value follows the same grouping rule. A computed lmx is obtained once. The selected operation determines whether to read a group's or Array's contents.

| Form | Actual material |
| --- | --- |
| `f()` | No actuals |
| `f(())` | One empty group |
| `f(a b)` | Two written occurrences |
| `f((1), (2))` | Two arguments: 1 and 2 |
| `f((a b))` | One group |
| `f((v := e))` | The same as `f(v := e)`: input `v`, by name |
| `f([v := e])` for an input `@:` | One Structure holding the expression, by position |
| `f(@S)` | One pointer to the whole Structure S |
| `f(S)` for nonoperator lmx S | S's contents grouped within their own region and passed to one input under its contract |
| `f(arg := @S)` | S supplied whole to the selected named input |

Naming an actual selects its receiving place without changing the right-hand grouping. Once the target has been selected, the call maps the grouping results to receiving places. An empty or multi-field group remains one argument; the receiving method reads its contents. Such a group is not an expression, so its fields name no inputs of the call. To pass one expression as a Structure, write it in square brackets.

<a id="two-kinds-of-receivers"></a>
Once a target has been found, its contract determines the role of each input. For example, `::` and modifiers read DATA without evaluating formal parameter initializers. The [composition operations](#composition) take different numbers of explicit sources. `copy` takes one, `merge` at least two and `import` at least one.

For ordinary calls the position of a form and the number of groups leave argument matching unchanged. Retained declarations and their associated bodies keep their written form and context. [Control forms](#control-form-body) take fields directly from the graph.

<a id="selection-examples"></a>
#### 7.6.2. Argument evaluation and defaults

Checks that need no argument evaluation run first. For example, an unknown name x in `f(x := touch())` is diagnosed without calling touch. If argument information depends on a computed lmx, checking continues after obtaining that value; completed effects are not repeated.

Demanded actual expressions run once. The order in which the arguments of one call are evaluated is not defined, as in C. A failed argument stops the call and prevents body entry. Necessary receiving places exist before expressions that use them. The selected mapping is retained throughout execution.

An admitted explicit argument sets the input value; its original initializer is skipped. Zero and explicit nil count as supplied values. An incompatible argument fails.

Omission follows the [frame filling rules](#retained-data-frame). A value from an active lexical frame is available even if the source declaration lacks an initializer.

The selected implementation supplies the initial value for a new place of its own. For example, `i :int (2 * 3)` already holds `6` by the time of the call. In `j :int f()` the graph retains the call `f()`. Entering the method does not trigger it. It runs in the frame if the initial value of `j` is needed.

The caller’s locals do not override this source. When the place has neither a ready value nor an initializer, dynamic filling may be available if permitted. Without an admissible source the place remains uninitialized.

An input's `required` checks explicit supply during call selection. For a direct call the translator refuses a call that does not supply a `required` input, at every level, native L2 included: it is the program's own requirement written in the source, and nothing is emitted for it into native code. Through a reference, compiled L3 and the interpreter check it before CODE; native L2 does not.

In CODE, it checks that same fact for the current call when execution reaches the statement. Initialization does not replace an explicit argument; [§17.3.10](#required-receiver) gives the full contract.

<a id="declaration-arguments"></a>
### 7.7. Passing a declaration for later execution

An argument that declares a variable is a **Structure in the DATA role**. The inner name and the initializer travel with it. Neither `item :int expression` nor `int(item := expression)` runs the initializer during argument passing.

An ordinary `Producer()` argument remains a CODE call. The receiving contract determines how to use an anonymous structure. Being a structure alone does not trigger a call.

The ordinary outer positional/name mapping selects the receiving variable. The declaration's internal name is never searched for in the callee's inputs.

| Actual | Selected input | Preserved value |
| --- | --- | --- |
| `item :int producer()` | Next positional input | The complete declaration Structure |
| `step := item :int producer()` | The outer label step | The same complete form, still declaring item |
| `step := @S` | The same outer label step | The whole pointer under step's requirement |

For reference inputs a and then b, `g(b :int producer())` supplies the declaration to a. Its internal name remains b, but producer has not run. To supply it to b, write `g(b := b :int producer())`. Renaming the inner declaration changes the stored form. The receiving input and the argument order stay the same. Through a signature-constrained reference, only the outer label uses the public-label map.

The formal keeps its requirement: `satisfies` checks the supplied declaration Structure against it. The initializer result does not replace that Structure, its internal type does not replace the formal's type, and the argument is not remapped to another position. For a target with no inputs, one declaration is an excess argument and is rejected without running its initializer. An applicable conversion converts the supplied Structure rather than executing its stored initializer.

The method can later execute the retained declaration explicitly. Each reached execution repeats the initializer and establishes or updates the corresponding place. Multiple written same-name declarations retain separate places under the [occurrence rules](#graph-field-occurrences).

When the receiving method executes the supplied declaration, the declared place joins its root CODE namespace. This does not add a field to the source DATA or CODE. The associated body uses that same place and the live source places of the supplied context; entering the body neither repeats the initializer nor copies the place.

The retained declaration remains separate from its latest computed value, and its physical parent remains the original argument Structure. Retaining the form does not extend a finished activation's lifetime. In the [iterator walkthrough](LMX_semantics_guide.en.md#declaration-arguments), try counting the calls. The step must run four times to produce three values and discover that the sequence has ended.

The following example uses a retained declaration to obtain one item and a separate body to process it. `while` repeats the body, `throw: Stop` reports the producer's declared completion, and `catch` handles that exit so `break` can leave the loop. Their full control rules follow in [branches and failures](#branches). Here they show why receiving a declaration differs from executing it.

#### 7.7.1. An iterator expressed through those two arguments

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

numbers:
    position :int 0
    return: int
    next:
        throws: Stop
        if: \position >= 3
            throw: Stop()
        \position += 1
        return: \position
    demo:
        \position := 0
        total :int 0
        cycles\iterate: item :int numbers\next()
            item *= 2
            total += item
        return: total
```

The call is `numbers\demo()`. Both next and demo take their result description from numbers. The explicit `\position` accesses its persistent graph field, and demo resets it to zero. Cycles is declared before numbers refers to it.

The first argument of iterate is the whole `item :int numbers\next()` declaration, assigned by position to iteration. The second is the associated body, assigned to body. These input names do not select same-named parts inside the supplied Structures. `iteration()` explicitly calls next once and establishes or updates item. `body()` doubles that same item and directly changes the original live total from demo.

| Attempt | next outcome | item after body | Original total |
| --- | --- | ---: | ---: |
| 1 | Increment position to 1 and return 1 | 2 | 2 |
| 2 | Increment position to 2 and return 2 | 4 | 6 |
| 3 | Increment position to 3 and return 3 | 6 | 12 |
| 4 | Throw Stop before incrementing | Body skipped | 12 |

Consequently demo returns 12, with four next calls, three body executions and final position 3. The catch covers iteration in that loop block, and break terminates the loop. No Stop escapes this path. Passing the declaration, reading item again and entering body add no extra next call.

The named equivalent supplies the same two arguments:

```lmx
cycles\iterate(
    iteration := (item :int numbers\next()),
    body := (
        item *= 2
        total += item
    )
)
```

The same [argument order rule](#named-actuals) applies to `iteration` and `body`. A present empty body differs from an omitted body. A genuinely nested declaration of item can shadow the supplemented root place, and independent receiving executions do not share an item stored in the source graph.

A body that is a single expression goes in square brackets:

```lmx
cycles\iterate: item :int numbers\next()
    [total := total + item]
```

With this body `demo` returns 6, the sum of 1, 2 and 3. The brackets pass the expression itself as the body. Without them `total := total + item` would supply an input named `total`, which `iterate` does not have.

<a id="control-form-body"></a>
**Why can `if` omit these brackets?** Control forms such as `if`, `while`, `for` and `each` read atoms and structures directly from graph fields. For example, `if` takes a condition and uses everything that follows as its body. There is no search for named arguments. The same applies to modifiers and groups opened by a type, such as `int: body := 5, var := 3`.

A method written in LMX follows the [ordinary call rules](#named-actuals). Both the [iterator `cycles\iterate`](LMX_semantics_guide.en.md#declaration-arguments) and package methods reached through a dot, such as `math.cephes\sqrt`, follow those rules.

<a id="declaration-observations"></a>
Executing the supplied declaration creates a local place; the associated body uses it under the receiving method's rules. The source declaration and its parent remain unchanged until an explicit graph write.

<a id="return-in-data"></a>
## 8. Results and return

DATA describes the result type, and CODE obtains its value. Reading the description executes nothing. A reached `return: value` evaluates the value, follows the [type-checking rules](#admission), and ends the call.

### 8.1. The result belongs to DATA's contract

`return: int` in DATA describes the requirement for an int result. Each activation obtains its own result when `return: value` executes in CODE. Bare return exits without a value; ordinary completion of the body likewise leaves the call without a return value.

To use a call's result, the receiving operation first reads its description in the callable's actual DATA. An arbitrary return field written inside the body does not replace that description. Closing a Structure does not itself return a value either. For example, `square := x * x` inside square is not a return: square names a Structure, not a writable result cell. A value is returned with `return: value`.

<a id="structure-result"></a>
DATA can describe a structural result in a nested return block, for example one with int fields x, y and z. This is a description rather than shared result storage. Constructing the returned value belongs to evaluation of the return expression; transfer itself preserves exact reference identity.

After acquisition, the actual result type and receiving operation determine processing. A computed lmx used as a value follows the [common grouping rule](#expression-structural-grouping), including the simplification of single-element wrappers. Group assignment can consume that value's elements under its assignment contract without an implicit copy or a special sole-argument rule.

Returning from the called Structure ends its invocation. The actor and active outer DATA owners retain their own lifetimes. Cleanup and exit ordering follow [the exit rules](#exits).

<a id="callable-observations"></a>
Across native → native, interpreter → native and interpreter → interpreter calls, compare the actual value, type and write target. Even when numbers agree, an input’s own address differs from the outer owner’s place address. A transparent binding directly accesses the selected caller place.

<a id="early-return-example"></a>
#### Example. `return` inside a branch

The method increments a counter and returns a value from the selected branch:

```lmx
stream:
    reads :int 0
    return: int
    next:
        \reads += 1
        if: \reads <= 3
            return: \reads * 5
        return: -1
```

Four successive calls to `stream\next()` from the initial state shown return `5`, `10`, `15`, `-1`. In the first three calls, `return` inside `if` ends the entire `next` call. In the fourth, the condition is false and the final `return: -1` executes. Each return preserves the counter increment; after four calls, `stream\reads = 4`. The [loop-reading example](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#op12--a-while-condition-repeats-evaluation-not-a-cached-first-result) uses this method.

<a id="completion-semantics"></a>
### 8.2. Block levels, return and end

Follow indentation to see which method returns. Returning to an earlier indentation closes all deeper blocks in both data and code. The words `return`, `end` and `until` do not alter indentation.

Here `if`, `else` and `return` are at the same level. Follow each path to the last line.

```lmx
place :@size_t reserve_query\find(arena item)
if: place = 0
    result@ := item\length
else:
    result@ := place@
return: 0
```

When `place = 0`, `result@` receives the length of the item. Otherwise it receives `place@`. Both branches reach the same `return: 0`. It ends the method containing the fragment. In DATA a `return` field would describe the result instead.

The meaning of optional `end: head` depends on the complete head, source position and context of use. Stored data may retain end as an ordinary field; a Mix document applies the Mix rules to it. These cases use the same parser.

[Parser and semantic boundary](LMX_grammar.en.md#parser-semantic-boundary) · [return and end](LMX_grammar.en.md#close). A fence of 3–80 dashes, blank physical lines, paired delimiters and protected literals retain their structural roles.

<a id="admission"></a>
## 9. Type checking and qualifiers

A **consumer** is an expression that uses the supplied value. The `satisfies` check follows the accesses the consumer makes. At each explicitly requested level it checks the fields in use. The [actor’s conversion table](LMX_semantics_guide.en.md#message-conversion-context) determines primitive compatibility. Child actors inherit the table.

The specified `test` then runs. This is the analytical part of the type check. For instance, a description can establish that an integer field exists. Checking whether the number is positive requires the value itself. [Assertions in code](operators/code-test.en.md#purpose-assertions) help express such conditions.

The `satisfies` result is cached, including checks made during compilation. [§9.3](#qualification) covers the modifiers `const`, `immutable` and `independent`.

### 9.1. What `satisfies` checks

If Consumer reads only `x`, the check requires `x` and a compatible type. An access to `x\y` checks `x` and the used nested field `y`. A successful `satisfies` preserves the value's actual type. The receiving variable keeps its declared type. Compare [three cases involving `Point` and `@T`](#declared-and-target-type) and the difference between `type` and `type@`.

<a id="analytical-tree"></a>
#### 9.1.1. Where requirements come from

| Description | Requirements |
| --- | --- |
| Consumer | The fields and operations it uses |
| An explicit structural template | Only model fields used by Consumer, matched by name |
| A named signature | Input types by position and the result type |

Unused fields remain graph data. A specified `test` checks field contents and method behavior. A computed access that is not yet known is checked once the required data is available.

<a id="three-argument-satisfies"></a>
#### 9.1.2. `satisfies(candidate, requirement, Consumer)`

`candidate` is the value being checked. `requirement` describes what the receiving place requires: in the declaration `p :@A`, `A` supplies that description. `Consumer` is the expression that uses the supplied value.

The structural model specifies field names and types. The `Consumer` expression determines which fields it reads, changes or calls. The candidate provides their values and locations in memory. The fields may appear in different orders in the model and the candidate.

<a id="satisfies-structural-model-example"></a>
##### Example T01. Model and candidate fields

`CoordinateModel` describes fields `x` and `y` of type `int`. `Scrambled` has those fields in a different order and an additional field, `extra`:

```lmx
CoordinateModel:
    x :int
    y :int

Scrambled:
    y :int 7
    extra :int 91
    x :int 4

CoordinateProbe:
    return: int
    run:
        # view refers to Scrambled under the CoordinateModel requirement.
        view :@CoordinateModel @Scrambled
        # x = 4, y = 7, so before = 47.
        before :int (view\x * 10 + view\y)
        # Change x in Scrambled.
        view\x := 9
        return: before * 100 + view\x * 10 + view\y
```

The three roles in this example are:

| Argument | Corresponding part of the example |
| --- | --- |
| `candidate` | `Scrambled`, the actual Structure whose address is passed to `view` |
| `requirement` | `CoordinateModel`, the model in the declaration `view :@CoordinateModel` |
| `Consumer` | The code in `run` that uses `view`: it reads `x` and `y` and writes `x` |

The model's `x` field is matched to `Scrambled\x`, and `y` to `Scrambled\y`. Although `x` is first in the model and third in the candidate, `view\x` selects the field named `x`. `view` refers to the same `Scrambled`, so writing through `view` changes the original Structure.

Call it from executable code:

```lmx
CoordinateProbe\run()
```

From the initial state shown, it returns **4797**:

1. `view` receives the address of `Scrambled` under the `CoordinateModel` requirement.
2. `before` receives `4 * 10 + 7 = 47`.
3. `view\x := 9` writes 9 to `Scrambled\x`.
4. The returned value is `47 * 100 + 9 * 10 + 7 = 4797`.

After the call:

| Field | Value |
| --- | --- |
| `Scrambled\x` | 9 |
| `Scrambled\y` | 7 |
| `Scrambled\extra` | 91 |

![The model starts with x. In Scrambled the last field x changes from 4 to 9. The values 7 and 91 stay put.](figures/LMX_semantics-scrambled.en.svg)

Call `CoordinateProbe\run()` again from this state and `x` already starts at `9`. This time `before` is `97`, so the second call returns **9797**. This tests whether both accesses [share a target](#pointer-assignment).

The full source example and its verification conditions are given in [T01](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#t01--a-models-physical-field-order-need-not-match-the-candidates).

##### Which requirements are checked

If Consumer reads only `view\x`, the used field `x` is checked against the model's requirement. For a model with a nested field `position\x`, an access to `p\position\x` requires the corresponding steps `position`, `int` and `x` in the candidate. The check thus covers the used fields at every nesting level explicitly accessed by Consumer. Primitive compatibility follows the actor's conversion table. For a callable field, the check covers the arguments, names, defaults, result and declared failures of that particular call.

Matching retains the actual candidate field addresses. Reads, writes and `@` then use those addresses without another name lookup. Matching reads field descriptions; a converter runs when a value is converted, and a specified `test` checks behavior under [§9.1.5](#graph-tests). The [execution mode](#argument-compatibility-stage) determines when `satisfies` runs.

Instead of a structural model, `requirement` can specify a [named signature](#fn-signature) created through `::`. Input types are then compared by position, along with the result type. Without the third argument, the receiving description `requirement` itself supplies the requirements to check.

<a id="correspondence-stability"></a>
#### 9.1.3. The cached result

A completed `satisfies` result is cached. Checks made during compilation are already in the cache. Type compatibility records the direction, complete requirement, and type and conversion context. An unfinished recursive check is not a successful result.

The address mapping refers to particular fields. It does not track graph changes. Writes keep their own rules: `S\x := value` preserves the declared field's type, `x := value` writes a working place, and `slots[n] := p` through `[]@` replaces a slot address. See [graph assignment](#graph-fragment-assignment).

<a id="argument-compatibility-stage"></a>
#### 9.1.4. When checks run

| Mode | Checks |
| --- | --- |
| Compilation | Check the affected calls and their data; cache `satisfies` results. Run specified `test` checks in the build-test phase. |
| Compiled L2 | No subsequent automatic `satisfies` call. User code invokes it explicitly. |
| L2 and L3 interpretation | Check when an operation is reached, within the [limit of automatic checks](#automatic-check-limit). |
| Compiled L3 | Check once at compilation what is known there, and the rest when the operation runs, within the same limit. |
| Explicit `satisfies` | Check the stated requirement and return 1 or 0. |

<a id="automatic-check-limit"></a>
**The limit of automatic checks.** The checks that native L2 makes while running must be cheap. The measure is about a tenth of the cost of an average operation; it is a guide, not a bound. The measure holds for each single operation on average and for all checks and diagnostics together. It compares the lengths once when an Array is assigned or passed, and it reads [`running`](#thread-poll-native), the flag by which a Thread is asked to stop, at intervals and not at every operation. Interpreted L2 and L3 check no more than the JVM does; this is the maximum.

- While running, an operation checks only its own operands, at its own place: a null pointer, an array index, a type that does not fit in a cast or in an element written to an array, integer division by zero, a negative array size, and the end of the stack or memory.
- The types of operands, reading a local place that has no value yet, access, and writing to a constant by name are checked by compiled L3 once, when the code is compiled. The JVM has no interpreter of the graph; this is the difference. The interpreter checks them when it reaches the operation.
- There are no other automatic checks. A check is no separate pass, leaves no record and sends no message. The failure arises in the operation itself.

A check that the program itself writes (`satisfies`, `required`, `test`) is its own code and keeps its rules.

For AOT, the `test` phase follows L1/C generation and precedes machine compilation. It starts in the interpreter, which calls native methods where they exist; testing does not force every nested call to be interpreted. A required `test` returning 0 stops the build.

The interpreter writes through a pointer by means of the same wrapper as L3, so an invalid write is found in the `test` phase, before compilation. L2 needs this first of all: its native code does not check writes.

<a id="native-l2-addresses"></a>
**Native L2.** The translator resolves names, applies declaration modifiers and checks known requirements before emitting code. Once compiled, L2 operates on addresses, offsets and ready values. Where the translator knows the Structure, it performs no runtime name lookup. A step by name through a place whose Structure becomes known only at runtime finds the field once, by comparing the addresses of the names, and then uses the address it found. It performs no modifier handling or automatic checks. For `const: a :int 5` it can use `5` directly in a computation. No graph read is needed for `a` or its `const` modifier.

A value read through a step by name that finds its field at runtime has the type that its position in the expression states: the receiving place or the other operand. The field's record holds the address of its type, and that address is compared with the stated type once, when the field is found. When the types are the same, each read is an ordinary load. When they differ, the conversion is selected when the field is found, from the conversion table of the actor running the code: each actor has its own table, and it can change. A receiving place takes any route the table permits; the value is converted to the other operand's type only when it widens to that type without loss. The selected route holds while the table is unchanged. Without a route the access fails and names the field and both types. A literal or `nil` next to such a read takes the field's type. When nothing states a type, the translator refuses and the program writes the type. Whether a value that arrives at runtime is fit is checked by `test`, not by the access: in the build's test phase, during `satisfies`, and wherever the program runs the check itself, native code included.

An explicit graph read or write in the program becomes the corresponding memory operation. Native L2 tracks neither reads nor writes. Field names remain graph data. An updated implementation takes effect after [explicit compilation](#explicit-compilation) and `endturn`.

DATA comes from the parent of the selected method. A named signature maps public argument names to positions.

<a id="graph-tests"></a>
<a id="test-receiver-contract"></a>
#### 9.1.5. Analytical checking: `test`

`test` checks a condition stated by the program. For example:

```lmx
test: op @checkIncrement
```

Here `op` is associated with the checking Structure `checkIncrement`. After checking used fields, `satisfies` passes the candidate to that Structure. An entire Structure is passed by its address, `@Struct`; the checking method receives an ordinary argument under its contract.

`test` belongs to Consumer, or to `requirement` when Consumer is omitted. Multiple tests run in order. The first 0 stops the check; success requires every test to return 1. Expected failures use `catch`; an uncaught failure does not become a successful check. The checking method must also have access to the fields it uses.

A stored `test:` form remains data. It runs for the corresponding `satisfies` check, in the build-test phase, or by a separate call. A nested Consumer owns its own tests; reading the graph does not run them. The association and test body remain in the graph for copying, serialization and editing.

A `test` is a check stored in the graph beside what it checks. It can be run whenever a check is wanted: during `satisfies`, in the build-test phase, or by a separate call, from native code as well. So the operations themselves contain no checks. A `test` may hold any code, not only checks of sources: a refusal of the translator is checked by an ordinary `test` that itself calls the parser or the translator. The checking Structure is an ordinary method, and a separate call is a call of it.

<a id="admission-recipes"></a>
### 9.2. Using the checks

<a id="admission-case-1"></a>
#### 9.2.1. Accept different Structures

Specify the used fields. Structures with those fields and compatible types fit the same Consumer regardless of their other fields or Structure name.

<a id="admission-case-2"></a>
#### 9.2.2. Check behavior

`satisfies` checks method presence and compatible types; `test` specifies the required behavior.

<a id="admission-case-3"></a>
#### 9.2.3. Distinguish values of one type

Use `test` to distinguish field contents. Matching types establish compatibility, not equal values.

<a id="admission-case-4"></a>
#### 9.2.4. Constrain a field's value

If `width = 32` is required, state that condition in `test`. A field named `width` alone is insufficient.

<a id="admission-case-5"></a>
#### 9.2.5. Change shared data

An explicit path writes to the selected target. Pointer assignment changes the pointer itself. Array assignment copies elements into existing storage. Inputs and locals belong to their call. A direct binding to a caller place writes that place.

<a id="admission-case-6"></a>
#### 9.2.6. Obtain independent data

An Array formal receives copied elements; a pointer formal retains a shared target, an alias. `copy` copies addresses; `merge` deep-copies the graph while preserving internal relationships. `immutable` prevents changes to the value.

<a id="admission-case-7"></a>
#### 9.2.7. Prepare call arguments

Every used external name needs a source under the [binding rules](#context). `context` permits caller lookup; `required` demands explicit input supply on every call. If no permitted source supplies a value, a primitive input remains uninitialized. An Array already has a constructed descriptor. Types and used fields are checked through `satisfies` under the execution mode's rules.

<a id="admission-case-8"></a>
#### 9.2.8. Pass a method as data

Pass a reference to the method. Checking particular arguments belongs to its later call; passing the reference does not execute the method.

<a id="admission-case-9"></a>
#### 9.2.9. Replace a method body

After adding an external dynamic dependency, check the affected calls. The positional signature describes inputs and results; the body determines the new external field uses.

<a id="admission-case-10"></a>
#### 9.2.10. Construct a Structure from a model

`merge` uses its first source as the model: a later compatible field replaces the corresponding slot, and a new field is appended. The result is a field sequence; an explicit group makes it one Structure. All sources are explicit arguments.

<a id="admission-case-11"></a>
#### 9.2.11. Resize

`sys.resize` preserves the descriptor address and moves storage when necessary. An L3 element reference stores the descriptor and index; a raw address into the old storage is not updated automatically.

<a id="admission-case-12"></a>
#### 9.2.12. Check a numeric range

State the allowed range in `test` or choose a checked converter. For example, 256 does not fit an unsigned 8-bit value. Compiled L2 calls the required check explicitly.

<a id="admission-case-13"></a>
#### 9.2.13. Add a converter

Add a primitive conversion to the actor's table. Consumer still uses the same fields; the available compatible conversions change.

<a id="admission-case-14"></a>
#### 9.2.14. Check an external resource

The resource wrapper checks its lifetime and access rights. The descriptor type describes its representation.

<a id="qualification"></a>
### 9.3. `const`, `immutable`, `independent`

| Modifier | Effect |
| --- | --- |
| `const` | Prevents writes to a binding |
| `immutable` | Protects the value through every reference |
| `independent` | Sets a new root's parent to 0 |

For each modifier the arena stores only marked addresses, meaning true; absence means false. Modifiers do not extend TypeRef or create combinations of types. Their written forms remain in the graph, and the translator consumes the marks when preparing code. Native L2 neither reads them automatically nor tracks graph reads or writes. `const` and `case` apply only to direct children of their group. A direct `case` child with a type head is a branch, not a declaration; nested declarations retain their ordinary role.

#### 9.3.1. `const`

`const` protects a binding in a frame or namespace. A declared Structure name has a constant binding without `const`. A direct `\` path accesses the graph, following the selected slot's write rules.

For a pointer, `const` prevents pointer replacement; `immutable` protects its target. `const: immutable` combines both protections. The modifier remains in the graph, for example on the path `D\const\Inner`.

#### 9.3.2. `immutable`

`immutable` applies to a primitive, a selected Structure tree, or an Array with its descriptor and elements. Protection covers the whole constructed value, including its type description. All references preserve its identity; qualification does not create a copy. An immutable external-resource descriptor does not prevent changes to the external resource itself.

A new value receives its immutable mark before publication, after the ordinary preflight. Its base TypeRef is retained; no separate immutable description is created for each base type. An existing immutable value retains protection; `immutable: Existing` does not make a published mutable Structure immutable merely by changing a mark.

Before publication, the whole constructed immutable tree is checked. This is an immutable-construction rule, separate from checking used fields through `satisfies`:

| Part of the value | Action |
| --- | --- |
| Child Structure whose parent is the current Structure | Check its tree |
| Stored reference to an external object | Require an already immutable target; do not traverse it |
| The root's external parent | Retain the link |
| Deferred expression or initializer | Retain CODE; check the result when obtained |

Primitives and methods are leaves of the parent topology. Data already stored in a method must meet the immutable requirement; inspecting CODE creates no future locals or results. A reference to an external Array does not include its storage in the parent tree. An immutable Array follows Array construction rules.

Stored CODE executes later under its own contract, for example reading mutable external data. A specified `test` checks that code's behavior. Calling a method, changing a local pointer or constructing a `merge` result does not remove protection from the original value.

Checking finishes before the entire immutable result is published. Failure publishes no partial result; earlier effects and writes are not rolled back. Ordinary `throw`/`catch` handles the failure.

The interpreter rejects an immutable write before changing the value. Compiled L3 rejects it once, when the code is compiled. Pointers are complete everywhere. In three cases, compiled L3, interpreted L3 and interpreted L2, a write through a pointer goes through one and the same [wrapper](#l3-array-reference), which checks whether the write is valid. Compiled L2 adds no automatic check; such a write has undefined behavior if the compiler did not reject it.

#### 9.3.3. `independent`

`independent` constructs a root with parent = 0, retaining its fields and internal links. It does not change an existing object's parent.

A method inside an independent Structure accesses its fields through internal links and uses explicit references, permitted `context` inputs and Messages. External names reached only through the removed parent link are unavailable. A supplied Array retains its dimensions and ordinary transfer rules.

#### 9.3.4. Combining modifiers

A modifier receives a value or declaration. Its position and grouping determine the argument: a declaration tail, returned expression or `merge` argument follows the corresponding method's contract.

With several arguments, the modifier applies to each in order. `const(a :int 1; b :int 2)` processes two declarations. `const: (a :int 1; b :int 2)` supplies one anonymous Structure as DATA. The same rule applies to `context` and `required`.

The result’s TypeRef describes its base requirement; modifiers are separate address marks. `independent` also sets the new root’s parent. The [eternal](#eternal) section describes the lifetime rules.

<a id="branches"></a>
## 10. Branches, loops and failures

Control methods select branches, repeat bodies and leave execution regions. Their graph records remain data; they act when executed as CODE.

Calls execute within a Message. A **turn** is one scheduled unit of its execution. Returning from a call does not itself end the turn; the [Message model](#messages) defines that boundary.

### 10.1. Branches and loops

[A control method](operators/control.en.md#purpose-operations) decides which parts of its argument Structure to execute and when. In DATA, a written `if`, `for`, or similar form is a stored Structure. A path such as `D\if` reads that record; execution occurs when a consumer uses it as CODE.

| Method | Order of work |
| --- | --- |
| `if` | Evaluate the condition once; execute the body when true. The condition is the first complete expression of the arguments, as for `while` and `until`; it is a value position, also inside a round group: in `if: (@(x) = p)`, `@(x)` is an address. |
| `else` | Belongs to the immediately preceding sibling `if` and executes when its condition was false. An intervening statement breaks the pair. |
| `match` | Select a branch under the expressed pattern contract. Admitted pair/group forms, `default`, union, and coverage follow the selected pattern family. There is no implicit fallthrough. |
| `while` | Check before each iteration; the body may execute zero times. |
| A body closed by `until` | Execute the body, then repeat while the postcondition is false. It executes at least once. |
| `for` | Initialize once; then repeat condition, body, and step in that order. |
| `each` | Consume container elements or an explicitly selected iterator. |

Range shorthands and other control families keep their own explicit contracts. An anonymous `until` body runs in the current activation. A named Structure with an `until` postcondition describes a callable whose body is that loop: construction in DATA stores it; an ordinary call executes it. The same headed form in CODE calls its head and supplies actual arguments under the common call rules. A [label](#transfer-labels) names a `while`, `for` or `each` loop or a `retryable` block that stands under a head that names nothing. For a loop with a postcondition that head is the head of the body itself, which `until` attaches: `grow:` … `until: n > 100`.

An iterator produces an element with `yield` and completes through declared `throw: Stop`. `None` may be a genuine element. Other declared failures propagate normally. A reference such as `words` and an explicit empty call `words()` have different roles.

The first field of `each` declares the element, as the first field of `for` declares its variable; the second names the source. The body follows them:

```lmx
Total:
    return: int
    run:
        numbers :[]int [3 5 7]
        total :int 0
        each: (item :int) numbers
            total := total + item
        return: total
```

`Total\run()` returns **15**. The round group only bounds the first field on one line; the same fields written each on a line of its own are the same loop.

A transfer selects a **region** and one of two **actions** — finish or restart. The whole loop and the body of one iteration are distinct regions. To repeat a particular part of the work, enclose it in a [`retryable` block](#suspension).

| Region | Finish | Restart |
| --- | --- | --- |
| Whole loop | `break` | — |
| Current iteration body | `continue` | `redo` |
| `retryable` block | — | `retry` |

After `continue` the loop proceeds as if execution had reached the end of the body. Thus `for` runs its step, `each` requests the next element, and `while` and `until` test their conditions.

With `redo`, execution returns to the start of the same body. The step, element retrieval and condition test all lie outside it. If execution reaches `redo` every time, the body repeats indefinitely.

Without a label, `break`, `continue` and `redo` select the nearest active loop, while `retry` selects the nearest active `retryable` block. A nested loop does not intercept `retry`, and a `retryable` block does not intercept loop transfers. The graph retains the loop body as written, with no hidden `retryable` block. A `return` written in a body that is handed to a method leaves the method in whose text the body is written, as it does in the body of a `while`.

A visible label can select an outer region. Both `continue` and `redo` require a loop, and `retry` requires a `retryable` block. A labelled `break` can also leave another region that permits such an exit. A transfer with no valid target is an error.

<a id="transfer-labels"></a>
In CODE a head that names nothing, whose only field is a loop or a `retryable` block, gives that region its name; `break`, `continue`, `redo` and `retry` with that name select it.

```lmx
outer: while: i < 3
    i += 1
    j :int 0
    while: j < 3
        j += 1
        if: j = 2
            continue: outer
        n += 1
```

Here `continue: outer` ends the pass of the outer loop from inside the inner one. The label is visible from the text inside its region. The loop can also stand on the next line, one level deeper than `outer:`; the graph is the same. A declared name keeps its meaning: where `outer` is a method, the form is its call.

For a loop with a postcondition the label is the head of the body. `until` is a block of its own: in the graph it and the body remain neighbouring fields of one level, as `if` and `else` do, and `until` takes the preceding Structure as the loop body when it runs.

```lmx
grow:
    n := n * 2
until: n > 100
```

Here `redo: grow` starts the body again, `continue: grow` goes to the postcondition, and `break: grow` ends the loop. A declared name keeps its meaning here too.

<a id="lazy-conditional-example"></a>
#### Example. Evaluating the selected branch

The conditional expression `condition ? yes : no` evaluates one of its two branches. Here the second branch contains a method that declares a failure:

```lmx
Unselected:
    return: int
    fail:
        throws: NotChosen
        throw: NotChosen()

LazyConditional:
    return: int
    run:
        throws: copy(@(Unselected\fail\throws))
        return: 1 ? 42 : Unselected\fail()
```

With the condition set to `1`, `LazyConditional\run()` returns **42**. The call to `Unselected\fail()` remains in the graph but never runs. Changing `1` to `0` selects the right branch and propagates the [declared failure](operators/result.en.md#base-failures) `NotChosen` to the caller. [Source example](../docs/spec/examples/expression_slices/003_lazy_conditional.lm3).

![The condition is one. The result is 42. No call to fail takes place.](figures/LMX_semantics-conditional.en.svg)

<a id="exits"></a>
### 10.2. Leaving a scope and running cleanup

`finally` registers an action in the current scope and defers it until the scope exits. When a transfer leaves several nested scopes, the innermost one runs its actions first. Each scope runs its actions in reverse order of registration.

This rule applies to normal completion, `return`, `throw`, `break`, `continue`, `redo`, `retry`, diagnostic termination, stopping and cancellation.

An exit that ends an activation first evaluates and retains its result or payload once, then runs applicable cleanups, transfers the value or control, and finishes the activation. Each crossed activation performs its own cleanup. A cleanup that itself exits does not re-enter its own action; outer cleanup obligations remain.

Frame values are not written back or reloaded during this process. Explicit cleanup writes change their actual graph or local targets. A returned reference keeps its identity and lifetime contract. Returning from a call does not itself perform actor end-of-turn collection.

<a id="exceptions"></a>
### 10.3. Recoverable failures and diagnostics

A **recoverable failure** is a named exit that the program's contract allows a caller to handle. `throws` lists failure names, not exception types. For each declared name a caller provides a `catch` or declares outward propagation in its own `throws`; otherwise the call is rejected. Detect an expected input problem with an ordinary condition and `throw`, rather than a diagnostic abort.

<a id="shared-throws"></a>
#### 10.3.1. Sharing a failure description

A finite list can be stored once and supplied with ordinary composition:

```lmx
SharedFailures:
    Missing
    Invalid
```

A consumer writes `throws: copy(@SharedFailures)`. The copied fields become its failure description; the written `copy` record remains in the graph. A stored reference alone and an explicit group around copied fields retain their own structural form, so they are not substitutes for this field-stream composition.

Qualify a list that would otherwise collide with the receiving name: `throws: copy(@(Steps\throws))`. Sharing a list neither inherits a handler nor removes the caller's obligations. A failure handled on every relevant path need not propagate outward; a rethrow or an uncovered path does.

Every selected operation exposes its finite list of recoverable failures at `target\throws`, including operators and system methods. For example, `throws: copy(@(sys.resize\throws))` uses the actual resize operation’s failure list without calling it. If the program explicitly chooses among several operations, its failure description uses the selected target or the union of all reachable targets’ lists. An adapter’s own failures also belong to its public contract. Translation diagnostics remain outside the recoverable-failure list.

#### 10.3.2. Throwing and handling

In `throw: Name(arguments)`, arguments are the data accompanying the failure, or its **payload**. They are evaluated before the current activation is exited under the cleanup rules. The call does not return its ordinary result. The selected catch container receives the payload in its DATA with the same argument mapping and checks used by an ordinary call.

A `catch` establishes a landing point in the caller's block. Its named handler bodies are skipped on the initial straight-line pass. A delivered failure selects only the corresponding body; normal completion then continues after the entire catch container.

This placement explains two useful arrangements:

- A handler before a call continues into the following region, so that call can be reached again as a new activation.
- A handler after a call continues beyond itself.

The scope extends to the next `catch` at the same level or to the end of the block. A handler can follow the call it covers. It also covers calls nested inside `if` bodies, loops and anonymous blocks. Sibling blocks retain their own transfer points.

At one level an automatically delivered failure with a given name must have a single matching handler, even across several `catch` containers. Nested blocks may each have handlers of that name. Explicit paths follow the [ordinary rule for selecting an occurrence](#graph-field-occurrences).

During failure delivery, throwing the same name again from the selected handler proceeds to the enclosing calling context instead of re-entering that handler. An explicitly called handler follows the normal failure rules of its own call. Unhandled declared failures propagate through matching `throws` contracts.

Some language operations expose **implicit failures** whose lists need not be written by the programmer. They use the same named handler mechanism, but catching them is optional. An unhandled implicit failure reaches the executing Message's root and stops that object's execution (`running = 0`).

<a id="admission-failure-name"></a>
When the interpreter detects an operation error in a correctly constructed graph, it uses the implicit failure name `interpreter`. This includes a type incompatibility found by automatic `satisfies` at a reached call. An explicitly called method, `test` or converter retains its own declared failure name and data.

Grammar errors, malformed graphs and violated kernel invariants have their own diagnostics. A statically known incompatibility in a call's data is diagnosed when that call is compiled. Program `catch` does not intercept these diagnostics. Compiled L2 does not call `satisfies` automatically; explicit program calls remain available.

<a id="catch-common-model"></a>
#### 10.3.3. Shared DATA and ordinary calls to handlers

A catch container is ordinary DATA for its named CODE children. Declare shared inputs once directly inside it; `return` there can describe a result. Each handler body is a child Structure, and no separate parameter tuple follows the container or handler name.

Payload delivery and an explicit call use the same argument, default, omission, admission, dynamic-binding, and retained-DATA mechanisms. A shared declaration is not automatically required by every handler: `required` and actual use determine the obligation. Grouping handlers does not itself fill missing inputs.

If `C` contains the intended catch, `C\catch\Name(args)` explicitly calls its named CODE. Each such call has [its own inputs and locals](#retained-data-frame). An omitted argument may take its value from the active frame with that header. Assigning to the input leaves the caller’s input unchanged. A handler can call another handler this way.

Repeated container names use ordinary indexed occurrence selection. Placing a catch inside outer CODE preserves ordinary access to already reached free names in the active lexical frame. It creates no separate hidden environment and does not extend the frame’s lifetime.

Failure delivery is different at the control boundary: it enters the selected handler point without adding an ordinary call activation, preserving the surrounding `return`, `break`, and `continue` targets. Its continuation is after the whole catch. Both forms use common binding and execution while retaining their proper control boundary.

```lmx
GreetingFailures:
    RetryGreeting
    SkipGreeting

Greeting:
    value :int
    return: int
    checkedGreeting:
        throws: copy(@GreetingFailures)
        if: value = 0
            throw: RetryGreeting()
        if: value < 0
            throw: SkipGreeting(value)
        return: value

Hello:
    run:
        int:
            first := 0, second := 0
        ---
            catch:
                RetryGreeting:
                    first := 1
            ---
            Greeting\checkedGreeting(first)
        ---
            catch:
                RetryGreeting:
                    second := 2
            ---
            Greeting\checkedGreeting(second)
        catch:
            badValue :int
            SkipGreeting:
                observed :int badValue
```

Each zero-valued call reaches its block's RetryGreeting handler. That handler changes the relevant local and continues to the following call, which starts again with its new actual. A negative value delivers an int payload to the outer `badValue` and continues after that outer handler. The two RetryGreeting handlers have distinct scopes and do not compete.

Adjacent catch containers can be combined only while preserving handler scope, shared DATA meaning, payload mapping, and continuation. Crossing an executable statement or a block boundary can change those properties. A handler without payload can share DATA with another handler when it neither requires nor reads an uninitialized shared field.

#### 10.3.4. Diagnostic termination

`sys.assert` checks an invariant. A false condition produces `AssertionViolation`, which is diagnostic rather than a recoverable `throw`. Ordinary catch cannot handle it, and it is not added to `throws`.

In the actor profile, diagnostic termination first follows the activation's cleanup rules, then delivers the diagnostic to the executing Message's diagnostic root. That Message receives no further turns. This does not make the failed turn successful or publish its pending outgoing Messages. The OS worker need not terminate, and stopping execution is distinct from destroying the object.

`log` and `error` record observations under their selected contracts. `error` alone does not imply a throw, assertion, return, or termination. Non-literal arguments are ordinary values: an unknown name is not automatically converted into a log string.

<a id="suspension"></a>
### 10.4. Restarting and suspending work

A `retryable` block encloses the part of a task that can be repeated. On reaching the end of the block, execution proceeds normally. Under the [common transfer rule](#branches), `retry` restarts the block. The form `retry: label` specifies which block to restart.

Suppose `each` visits a sequence of files. For each file the program computes a checksum and then sends the file. Only the transmission goes inside `retryable`.

If the connection drops, `retry` sends the file again using the existing checksum. If the file changes, `redo` starts processing the same file again by recomputing its checksum. Use `continue` to skip the file or `break` to end the entire traversal.

In the [example using all four transfers](../docs/spec/examples/control/finish_restart.lm3), the loop condition is checked twice. The program enters the loop body three times and starts four attempts.

Before a restart, the scopes being left run their [cleanup actions](#exits). Both `redo` and `retry` preserve the current working values in the same call. Graph edits, external effects and already published Messages remain in effect. A program that needs rollback must provide it explicitly.

The transfer itself neither publishes data nor restores an earlier environment. Any call or exit reached again follows its ordinary rules. The payload of a caught failure remains available as explicit arguments to its handler.

`yield` returns a produced value while suspending its activation. The activation retains its inputs, namespace, and working values for resumption. They are neither published into the graph nor reloaded from source on resumption.

Producer inputs are fixed when that activation begins. A later caller of `next` does not replace them with its own dynamic context. A separately called next-wrapper has its own inputs unless an explicit operation modifies the producer's saved state.

<a id="lmx-link"></a>
## 11. Addresses, links and pointers

A value and the place holding it are different objects of an operation. Reading a place obtains its value; taking its address identifies that place under the selected type and execution-level rules. A reference to a Structure also differs from a reference to the cell that stores that reference.

Prefix `@` takes the selected place address of a variable of any pointer type, including `lmx`. For a directly named Structure, `@Struct` gives the Structure’s address. Adjacent postfix `@` dereferences, so `@ptr@` gives ptr’s value and `@int_value@` gives int_value’s value. Address taking binds before dereferencing, which binds before a `\` transition.

### 11.1. A link and a pointer of type `lmx`

A **link** is a mention of a Structure in the text: its name, the atom `Struct`. A link has no cell of its own. So `@Struct` is the address of the Structure itself.

A variable of type `lmx` is a typed pointer, not a link: `ptr :lmx @Struct`. It has a place of its own: `@ptr` is the address of that place, and `@ptr@` is the value kept there, the address of `Struct`.

The type `lmx` means a pointer to any Structure. It is written without `@` because `@` cannot say this: `@Point` points only to a `Point`, and a single `@` is a void pointer.

In the `{type value}` record of such a variable, `type` refers to the `lmx` description and `value` holds the target address. Copying the value copies that address and keeps the target's parent; no second header of the target and no extra level of indirection appear. `x :lmx @S` is a checked initialization of the pointer, not a general cast from any address.

The distinction matters when passing a structure to an expression:

| Form | Meaning |
| --- | --- |
| A link (the bare `Struct`), or an expression returning `lmx` | An operator follows its template; the Structure's contents are grouped within their own region, with the ordinary simplification of single-element Expression wrappers. |
| `@Struct` | The address of the directly named Structure. |
| `@ptr`, for a pointer variable of any type, `lmx` included | The address of the variable's place. |

The value of a variable and the address of its place are distinct. A directly supplied pointer retains its value; `@ptr` passes the place address, and `@ptr@` returns the pointer stored there. `p := ptr` consumes its right side under the ordinary contract; adding `@` does not silently replace the value’s meaning.

A visible structure name on its own yields a **link**. Obtaining the link does not call the structure. In DATA, `S: Other` stores a link to `Other`. The target keeps its original [lexical parent](#parent-receiver). A whole-object consumer follows the link according to its contract.

Named and anonymous groups are LMX arrays. In an evaluated expression a bare declared structure name denotes the group of its contents. Expansion continues when a group member is itself such a name.

The [grouper](#grouping-and-evaluation) removes single-element Expression wrappers. An empty or multi-field group remains one occurrence. Adjacent expressions stay separate. The link target and the source graph remain intact.

Pointer depth counts successive pointer levels; Array rank counts its axes. A pointer to a pointer has depth two. A matrix has rank two whether it is accessed directly or through a pointer. These counts describe different relationships.

### 11.2. Arrays and pointers

Arrays store elements of their declared type directly. `[]int` stores integers, `[]@` raw void-pointer addresses, and `[]lmx` link values. For untyped `[]`, the implied element size is `sizeof(unsigned char)`, one C byte: arbitrary flat data can be copied into it bytewise. A `[]@` element need not point to an arena record. Admission from `lmx` to `[]@` exposes the target Structure's storage contract; the reverse is not an implicit conversion. A checked `lmx` element must address an arena value.

Typed pointers to structural data support their target's operations: an Array pointer can be indexed and a callable pointer can be called. Assignment follows the separate [pointer-assignment rule](#pointer-assignment), including the actual type of its right side. Access through the pointer preserves the target's type and group or Array boundaries.

Pointer depth and Array rank are independent finite quantities. The language does not limit pointer depth. An Array has at most `sizeof(size_t) * CHAR_BIT - 1` axes: 63 with a 64-bit `size_t`, 31 with a 32-bit one. A graph path such as `S[i]\[j]\[k]` follows successive objects. It is different from the rectangular dimensions of one flat Array, such as `[][][]int`.

<a id="pointer-assignment"></a>
### 11.3. What assignment copies

An assignment resolves its destination and obtains the required right-hand side once; the order of the two is not defined, as in C. The receiving type, conversion table, and `satisfies` determine which operation is admitted.

| Destination and right-hand side | Effect |
| --- | --- |
| Pointer place and pointer value, including `@Struct` | Store the admitted address in the pointer place. |
| Pointer place and a number | Check the number as an address candidate for the receiving pointer type. |
| Pointer to Array and Array value | Copy elements into the target Array's existing storage. |
| Array place and Array value | Copy elements into its existing storage. Preserve its descriptor, parent, TypeRef, length, and storage pointer. |

| A declared Structure name on either side | Its fields are assigned by position. |

For `p :@int`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. A failed address check does not change that interpretation. Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. To write the selected scalar target, use its explicit dereferenced place, for example `p@ := 16384`.

Assignment to a typed Array checks the type and the written extents, and saves the required source values before writing. An Array of a fixed length takes only an Array of the same length. An Array without a fixed length gets the length of the source. The call owns its input place. Passing a pointer allows a shared target.

The declaration `held :@ (group)`, including `held :@ ()`, creates a pointer to the written anonymous Structure. To redirect another pointer to a newly constructed group, first write `replacement :@ (copy(@Source))`, then `p := replacement`. The second line has an ordinary pointer value on the right, so pointer assignment applies.

An Array instance arises under the common place-filling rules. A supplied actual replaces its own default; an unused default is not evaluated. A computed type first receives a description in the frame’s local type descriptor. A missing required value source gives the ordinary argument error. An explicitly empty Array is a value; a materialized Array has its own descriptor in `value`, not an `uninit:Array` payload.

Declaring a pointer creates its place and required type descriptions, not a target Array instance. Ready static primitive, pointer and Array descriptions are shared across the process.

A computed description retains the complete source expression and its lexical context, and each evaluation creates it in the frame’s local type descriptor. It is itself a Structure checked through `satisfies`; equal computed extents do not require equal local-description addresses. A user Structure is its own type description.

<a id="array-copy-reference-example"></a>
#### Example. Copying elements and passing a pointer

Assignment fills an existing Array. A pointer provides access to the original Array:

```lmx
ArrayCopyProbe:
    return: @
    run:
        throws: copy(@`:=`\throws)
        destination :[]int [1 2 3]
        source :[3]int [8 13 21]
        destination := source
        reference :@[]int @source
        reference[0] := 99
        return: (destination[0] source[0] reference[0])
```

`ArrayCopyProbe\run()` returns the group **`(8 99 99)`**. After `destination := source`, both Arrays contain `[8 13 21]` in their own storage. Writing through `reference` changes the first element of `source` to 99; the first element of `destination` remains 8.

`destination` retains its `[]int` type, length 3 and original descriptor. `reference` points to the existing `source` of type `[3]int`. [Array assignment contract](../docs/spec/ARRAY_STORAGE.en.md#array-admission).

<a id="method-reference-assignment"></a>
### 11.4. References, copying and local places

`p :@ @method` declares a pointer to the known method Structure without calling it. `p := @otherMethod` changes its target when the types are compatible; `p := 0` sets null. Another pointer holding the desired address is supplied by its value. Adding `@` to it instead takes the address of its own cell.

A stored callable pointer `b` is called explicitly as `b(args)` or `b: args`. `(b@)(args)` dereferences first and then calls the obtained target; `b(args)@` reads the call’s result. Pointer levels are not removed merely to fit an argument type. A bare reference does not itself perform a call.

For an owned input or CODE local, `@x` addresses the working place of `x`. Writing it leaves the initial source unchanged. With explicit transparent binding, reads, writes and `@x` operate directly on the caller place without copying back.

Storage for any returned local value is provided automatically. This covers the address of a local variable and the address of a computed result.

```lmx
Half:
    right :@int
    return: @int
    half:
        return: @(right@ / 2)
```

Here `right@ / 2` is evaluated once. After `half` returns, the address still refers to the result. This requires neither `new` nor a graph write. References to the same returned place retain their shared target. The rule does not prolong the lifetime of arbitrary external memory. If `right` addressed 8, the caller reads 4. A `return: @x` preserves a valid address of the selected place, while `return: x` passes the result under its ordinary contract.

<a id="arrays"></a>
## 12. Arrays, storage and indexing

An Array has a stable descriptor and separate [element storage](reading/arrays-lists.en.md#reading-connection-memory). Its type specifies element and axis requirements; axes are its dimensions. The instance holds its current length and storage reference. A dynamic Array may allocate extra storage: its [capacity](LMX_semantics_guide.en.md#length-and-storage) is at least its length.

### 12.1. Arrays, types, and element storage

An Array has a stable instance descriptor with `parent`, `length`, and `storage`. Its elements occupy one contiguous block. A rectangular multidimensional Array does not allocate a separate graph object for each row. For shape `[d0, …, dN−1]`, its total length is the product of the extents, with the last index varying fastest.

An ordinary `[]T` stores values of T directly. `[]@` instead stores raw void-pointer addresses; those addresses do not automatically designate typed graph records. A value of type `lmx` can be admitted to the raw structural-address view, while an arbitrary `[]@` is not implicitly narrowed to `lmx`. Copying an lmx value retains its target address and does not copy the target's header. `@ptr`, where `ptr :lmx @Struct`, gives the variable’s place address.

#### 12.1.1. Constructing an Array

An Array receives its own descriptor in `value` when its place is filled. A supplied actual skips the default, and a computed type is first evaluated in the frame’s local type descriptor. A missing required value source is a filling error. An explicit empty `[]` is a value. Declaring a pointer to an Array does not create a target instance.

| Form | Construction |
| --- | --- |
| `arr :[]int` | A dynamic int Array place filled under the ordinary argument rules; no own initializer. |
| `arr :[3]int` | An Array place requiring three int elements, filled under the ordinary argument rules; no own initializer. |
| `[]T: [values]` | An anonymous initialized instance. |
| `arr :[]T [values]` | A named initialized instance. |
| `p :@[]int` | A pointer place and its type descriptions, without constructing the pointed Array. |

Constructing the descriptor does not guarantee zero-filled storage. A supplied initializer is consumed by the initial construction contract. A structural element is nested under its Array; a primitive element occupies storage without acquiring a separate parent field. Written method and initializer records remain in the clean graph, and inspecting TYPE does not execute them.

<a id="structure-instance"></a>
An element whose type is a user Structure becomes a new instance of that Structure when nothing is given to it. The instance is made as `merge` makes one: a deep copy with [one map](#merge-graph-copy). It shares no record with the model at any depth: a write to `xs[0]\detail\n` changes neither `Model\detail\n` nor the other elements. The same holds for the elements that `sys.resize` adds. A written `@Model` makes no instance: it is a reference to Model itself. In `xs :[2]Model [@Model @Other]` the elements therefore are `Model` and `Other` themselves, and a write to `xs[1]\n` changes `Other\n`. A bare name in the list, `[Model Other]`, gives new instances with a copy of the fields.

When a call requires the type of an Array or the target type of a pointer to an Array, it uses the [type descriptor](#get-type-descriptor): shared for a constant type or local for a computed type. Each instance has its own descriptor. The current length and storage reserve thus belong to the Array itself.

<a id="sized-array-requirements"></a>
#### 12.1.2. Axis requirements

Each `[]` or `[extent]` adds one axis, from outermost to innermost. Empty brackets leave the size unspecified. The complete requirement determines the TypeRef: shared for a constant type and local for a computed type.

```lmx
values :[][3]int [1 2 3 4 5 6]
values :[][]int [1 2 3; 4 5 6]
values :[][]int [[1 2 3] [4 5 6]]
values :[][3]int [1 2 3
                 4 5 6]
```

These separate examples have the same ordered payload. The first and fourth keep width 3 in TYPE; six elements then determine the other extent as 2. The middle two leave both sizes unspecified. Written row boundaries check rectangular input and flatten it, but neither become persistent shape metadata nor specialize the type. A newline inside the bounded initializer is whitespace. To retain both extents, write `[2][3]int`.

![With width 3, row 1 and column 1 give flat index 4, containing 5.](figures/LMX_semantics-flat.en.svg)

A flat `[][]int: [1 2 3 4 5 6]` is valid without guessing a rectangle. Flat operations remain available; only an operation needing unknown axes diagnoses missing shape. One missing extent can be derived by exact division of the current length by the positive product of the known extents. Multiple missing extents remain unknown. A known zero product and zero length do not determine another axis: `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, whereas `[2][0]int: []` is fully specified.

A noninteger or negative extent, contradictory rows, violated explicit extent, or nonexact division is invalid. For example, `[][3]int: [1 2 3 4 5]` cannot be repaired by padding or truncation.

When every extent is written, a flat list must hold exactly as many elements as the extents give: six for `[2][3]int`. `[2][3]int: [1 2 3 4 5 6]` fills both rows. A list of five or seven elements is invalid for `[2][3]int`. The list carries no TYPE of its own, so its elements are parted by the written extents. An Array has a declared TYPE, and its assignment compares the TYPEs (12.1.3).

An extent written in brackets is a value expression (VALUE) within a type requirement (TYPE). In `[2 * 3]int`, for example, the graph builder obtains 6 immediately and creates the same type as for `[6]int`.

When the expression contains a variable, a call or a user-defined operator, its value becomes known at runtime. For `[][sizes[axis]]int` the program reads an Array element. For `[][length(row)]int` it calls a method. The builder stores the expressions in the fields of a single Structure. Its [system name](LMX_grammar.en.md#dynamic-type-postfix) shows where the results go in the type.

When the active frame needs a concrete type, the expressions are evaluated once in their original context, from left to right, before the initializer elements are checked. Reusing the resulting requirement does not repeat these computations.

The meaning of each count depends on the brackets or parentheses around it.

| Prefix | Interpretation |
| --- | --- |
| `[N]T` | One axis of size N; N may be zero. |
| `[](N)T` for positive integer N | N axes with unspecified sizes. |
| `@(N)T` for positive integer N | N pointer levels. |
| `[](sizes)T` for a nonempty one-dimensional integer Array | Exact outer-to-inner extents supplied by its elements; zero extents are permitted. |

![[3]int has one axis of length 3. \[\](3)int has three axes of unspecified lengths.](figures/LMX_semantics-brackets.en.svg)

Given `sizes :[]int [2 2 3 3]`, reading `sizes` in `[](sizes)T` yields the same concrete type as `[2][2][3][3]T`. An individual extent may be zero. The number of axes and the pointer depth must be positive.

If `N` is a variable, both `@(N)T` and `[N]T` require a number from the frame. In `[]T` there is no expression to evaluate. The extent is unspecified, so the Array length can change. A pointer always has a definite depth.

In a VALUE or PLACE role, `Struct[2]` instead selects index 2. Thus `Struct[2]:= [a b]` writes that existing slot just like the spaced `Struct[2] := [a b]`; it is not an Array declaration.

<a id="array-void-element-type"></a>
#### 12.1.3. General Array requirements and assignment

An Array TYPE may omit its element type. Its implied element size is `sizeof(unsigned char)`: one C byte. Untyped `[]` therefore provides byte storage into which arbitrary flat data can be copied bytewise. Its length and allocation follow the ordinary storage rules. The byte storage has a different element contract from the raw-pointer Array `[]@` and the structural reference type `lmx`.

The same omitted-element form supports axis requirements: `[](3)` requires three unspecified axes; `[]([2 3])` specifies extents 2 and 3. The parenthesized material describes rank or extents, not a base model.

Consuming a constant requirement as TYPE obtains its shared description; each evaluation of a computed requirement creates a frame-local description. An Array instance is constructed when its place is filled under the ordinary rules. When copying a flat typed representation into this byte storage, its byte size and its source element count are different quantities.

For typed Arrays, assignment copies admitted elements into destination storage. It preserves descriptor, parent, and TypeRef. The same requirements on extents apply as in initialization, and required RHS values are saved before the first store. The number of axes must be the same and two written extents of one axis must be equal: `[1][3][2]int` takes neither a `[3][2]int` nor a `[6]int`, although all of them hold six elements. An open axis of the source is checked at execution, an open axis of the destination takes any length. If the destination has no fixed length, its length becomes the length of the source.

`u :[]int [1 2 3]` and `b :[3]int [0 0 0]` are separate declarations.

`u := b` copies three elements. The type of `u` stays `[]int`.

`b := u` is not an error: length 3 matches `[3]int`. The length of `u` can change, so it is compared during the assignment: in L3, in the L2 interpreter and in compiled L2. With any other length the assignment fails with the implicit `interpreter` failure, as an index out of range does. Compilation of all three emits only a `warning`: a compiler message after which the program is still accepted.

To retain an existing Array’s identity, pass a compatible pointer such as `@b` to an `@[]int` input. Constructing an Array for the new call differs from assigning to an established Array. The latter copies elements after checking shape.

An actual Array copy has separate backing. Reference transport and returning a reference do not hide a copy to repair lifetime. Shared backing remains subject to Message ownership boundaries.

<a id="array-capacity"></a>
#### 12.1.4. Canonical type and capacity

Equivalent spellings of a ready static type may share one description. Its requirement includes element type and storage, pointer levels, axis count and order, and explicit extents. Modifiers are separate address marks. A variable’s name, initializer rows, current length and reserve add no TYPE requirements.

A computed type retains its source head and the structure of its expressions. `[n]int` remains `[n]int`, while `[e + 1]\(i + 2)@(j + 1)` preserves the entire spelling. There is no `[n0]` or `[e0]` substitution. Each evaluation runs in its own lexical context and creates a description in the frame’s local type descriptor.

| Requirements | Relationship |
| --- | --- |
| `[]int` at lengths 2 and 3 | One static TypeRef; length belongs to the instance |
| `[][]int` and `[](2)int` | One static requirement |
| `[2][3]int` and `[3][2]int` | Different ordered axis constraints |
| `[5]int` and `[]int` | Fixed and unspecified extents |
| `[2 * 3]int` and `[6]int` | One final extent; the computed source head is retained |
| `[a]@(b)T` and `[c]@(d)T` | Different source expressions; the frame determines their results |
| `[n]int` with `n = 4` | A local result description with extent 4 |

**Materialization.** Dense storage appears under the ordinary place-filling rules after the type and required values are known. A supplied actual skips its own default. A missing required value source gives the ordinary argument error. The local description is not automatically interned into the shared table, even if another frame obtained equal extents; the description is itself a Structure subject to `satisfies`.

**Compatibility.** Equal TypeRefs identify one type; different local-description addresses do not prove incompatibility. `satisfies` checks the complete receiving requirement. An input `[5]int` admits an evaluated `[n]int` when `n = 5` and rejects it when `n = 6`.

Compatibility when passing a pointer does not guarantee that the Arrays can be assigned to each other. A parameter of type `@[]int` can point to a `[2][3]int` Array, which retains both axes. Assignment checks the destination shape. The length of a flat six-element Array alone does not imply the shape `[2][3]`.

**Storage and capacity.** Once the counts are known, the storage policy depends on whether any extent was left unspecified.

- When all extents are specified, including zero extents, the descriptor and fixed storage are allocated when the instance is created. The length is immutable. The instance has no capacity, so `sys.capacity` and `sys.reserve` do not apply.
- When any extent is unspecified, storage is dynamic. Its reserve is proportional to the written axes without a prescribed multiplier. Capacity is at least length; `sys.capacity` returns its current value.

`sys.reserve(S,n)` changes dynamic reserve alone. An admitted `sys.resize(S,n)` separately changes dynamic length/backing while retaining descriptor identity and respecting the written extents. It does not turn fixed storage into dynamic storage. Array assignment changes the elements and, where the length is not fixed, the length. Raw addresses into backing retain ordinary relocation limitations after a resize.

Known or uniquely derivable dimensions come from TYPE and current length; capacity is never an access bound. A View keeps its validated instance access context in its system parent, separately from immutable TYPE and reserve. Direct low-level descriptor writes must preserve the same invariants.

Referenced type descriptions remain stable. Same-context attachment preserves admitted references; restoration in another context interns equivalent descriptions and relocates TypeRefs. A restored fixed Array still has no capacity, while a dynamic Array may use capacity equal to length or a permitted larger reserve.

<a id="l3-array-reference"></a>
<a id="structure-index"></a>
#### 12.1.5. Indexing and addresses

An L3 pointer to an Array element stores the descriptor reference and an explicit index, rather than a storage address. It therefore follows relocated backing through the current descriptor without pointer repair. L3 primitive pointers likewise have their own types; pointer depth is arbitrary and finite. Raw L2 addresses do not move automatically with storage.

`length(array)` is the total element count, not the first dimension. A single Array index is always linear. A full multidimensional coordinate is reduced in row-major order:

`k = (...((i0 * d1 + i1) * d2 + i2)...)`.

L3 and interpreted L2 check [the final index](LMX_semantics_guide.en.md#linear-index-example) once against `0 <= k < length(array)`. They do not independently check each coordinate. In shape `[2,3]`, coordinate `[0,3]` has index 3 and selects the same element as `[1,0]`; index 6 fails with the implicit `interpreter` failure. Index computation must not wrap an invalid mathematical result into a valid element. Native L2 omits automatic checks without making invalid accesses meaningful.

Adjacent `matrix[i][j]` indices use one flat Array and known strides. `a[i]\[j]` instead follows the selected reference before the next access. Intermediate coordinate steps create no row descriptors. Missing, underdetermined dimensions produce the ordinary diagnostic when coordinate access needs them.

In `array[-1:]`, the number `-1` specifies the [start of a slice](#array-operations). For a nonempty array this slice contains the last element. In `array[-1]`, the same number is a scalar index, which cannot count from the end.

Negative relative pointer offsets, such as `(p - 1)@`, follow the pointer's allocation and lifetime rules. Reads, writes, and address-taking share the same address calculation.

A raw storage-address write uses the `[]@` view:

```lmx
@[]@:
    destination := @myStruct, source := @templates
destination[0] := source[0]
```

This replaces the address stored in destination slot 0. The slot's own address stays unchanged; the pointed record is shared, not cloned or reparented. Subsequent named lookup reads the name associated with the new stored value address. There is no separate slot name to preserve or register. This differs from `S\x := value`, which writes a declared value place while preserving its type.

`S\(N)field` selects the Nth occurrence of that name. Index brackets and an explicit call of the exact method `` `[]` `` share preparation and select the same operation. The exact key bytes are `60 5B 5D 60`. Ordinary dense elements hold their declared T values.

<a id="get-type"></a>
<a id="declared-and-target-type"></a>
#### 12.1.6. Inspecting a type

`type(x)` returns the `lmx` value from the `type` field of the `{type value}` record. For a frame variable this is its declared type even after structural admission. Ordinary argument rules apply. Constant primitive, pointer and Array types use shared descriptions. Each evaluation of a computed type creates its concrete description in the current frame’s local type descriptor. A user Structure is its own type and needs no additional descriptor.

In `type@(p)` the `@` touches `type`. The operation follows the entire pointer chain to the final target and returns its type. A null pointer at any step yields `nil`. For example, `type(@double)` gives `@double` and `type@(@double)` gives `double`. To name the known type simply write `double`.

Given `point` declared as `Point` and `T :lmx type(point)`, compare three independent declarations for a compatible `ColoredPoint`.

| Form | Outcome |
| --- | --- |
| `v :T @ColoredPoint` | `type(v)` gives `Point`, `type@(v)` gives `ColoredPoint` |
| `p :@Point @ColoredPoint` | The structural requirement is satisfied |
| `p :@T @ColoredPoint` | Rejected because a pointer to the variable `T` is required |

For Structures, `satisfies` applies the common structural admission algorithm. Primitives and Arrays each follow their respective rules.

Constructors such as `[]T`, `[N]T`, `@T` and `->` form complete type descriptions. `types` returns a sequence of references to selected field types.

```lmx
[]int:
    short := [1 2], longer := [1 2 3]
lmx:
    shortType := type(short), longerType := type(longer)
```

Both queried descriptions are the same `[]int` type. Resizing or reserve does not change it. A saved TypeRef continues to refer to that immutable description even if some place is rebound later.

`type` uses the selected place, including a field, cell or dense Array element. An arbitrary address without a typed record supplies no type description. After graph replacement a new lookup reads the replacement while an old address remains unchanged.

`sys.descriptor(TypeRef)` returns the canonical type description itself, as explained in the next section. Machine element types retain their C99 target-profile meaning, including plain `char` signedness.

<a id="get-type-descriptor"></a>
### 12.2. The shared description of a type

For an ordinary Structure or Array instance, `sys.descriptor` returns the addresses of the header fields `parent`, `length` and `storage`. For a shared system type description, it returns the description itself.

Resemblance in names or fields does not turn a user Structure into a system primitive, pointer or Array descriptor.

```lmx
obj :[]int [1 2 3]
savedType :lmx type(obj)
@:
    valueFields := sys.descriptor(obj)
    typeInfo := sys.descriptor(savedType)
    currentTypeInfo := sys.descriptor(type(obj))
    primitiveTypeInfo := sys.descriptor(int)
```

Here obj is a typed Array, and `valueFields` contains the addresses of its header fields. `savedType`, `typeInfo`, and `currentTypeInfo` refer to the same immutable type description. That description contains the primitive or element storage contract, rank, written axis constraints, and compatibility relations. Unspecified axes stay unspecified; observing initializer rows does not create per-object type metadata.

Reserve and admitted resizing preserve an Array’s type. Rebinding a pointer preserves its declared type while `type@` can report a different target type. Since `savedType` is declared as `lmx`, `type(savedType)` gives `lmx`.

<a id="references"></a>
## 13. Field paths and graph navigation

An explicit path selects fields or indexed elements in the graph. A bare lexical name can denote a working place of the current call. Local assignment and a graph-path write can therefore address different places.

### 13.1. Following a path

The whole path `object\field\nested` is one LMX Structure headed by `\`. Its `storage` holds the steps in source order. An ordinary step holds a ready pointer. If a slot contains a computation Structure, that Structure executes in the current frame and must return the pointer for the next transition. The graph has no parallel table of paths or runtime names for native L2.

```lmx
light\(choose(type(pixel)))\white()
```

A computed slot receives the current path Structure as its selection context. The operation name `choose` and names inside its arguments resolve in the current frame. Parentheses show a computation in source; the graph uses the type of the slot content. An ordinary `object\choose` transition still selects the literal field named `choose`.

The `\` separator adjoins both parts of a path. Indexing `a[i]` selects an array element; successive LMX transitions may traverse ragged nested arrays and named fields. That does not turn the path into coordinate indexing of one rectangular array.

A same-name occurrence is selected by a parenthesized expression before the name: `struct\(index)field` or `(index)field`. The closing `)` adjoins the name. The index counts all same-name physical fields of the owner in storage order, without first filtering by the expected type or callability. Neither the first nor the last occurrence is chosen implicitly.

The form `(exp)name` retains its complete written head and contains the expression `exp` and the name `name`; for a call, the second part is the Structure `name(args)`. Expressions are not replaced by `n0` or other template numbers in the name. Computed type forms such as `[n]T` and `[n]@(m)T` likewise preserve their complete form and lexical bindings.

Dereferencing uses postfix `@`: `ptr@`. Prefix `@` takes the address of a variable's place, or the address of a directly named Structure itself. Address taking binds more strongly than dereferencing, which binds more strongly than the `\` transition. Thus `@ptr@` returns the original pointer value, and `@int_value@` the original integer value. The base, index and each call are evaluated once. Repeated backslashes do not specify dereference depth.

The graph distinguishes occurrences even when their names and finished values coincide. Repeated declarations are allowed. In CODE, once another declaration appears at the same level, selecting that name requires `(i)`. A nested declaration retains its ordinary lexical scope. Written streams and grouping determine argument boundaries; arity is not guessed to fit a signature.

A nested form retains its position in the source tree. An `if:` inside DATA Structure D is reached through `D\if`. Declarations encountered inside type and modifier forms are visible to the current frame under the common rules, but frame visibility does not flatten the source graph.

<a id="choose-type-branch"></a>
#### `case` branches and implementation selection

Here `math` is an ordinary Structure declared in the same text. The path `math\case\double` selects one of its branches. To access the kernel package of the same name, put a dot after `math`, as in `math.cephes\sqrt`.

```lmx
math:
    case:
        double:
            x :double
            return: double
            sqrt:
                return: c.sqrt(x)
        float:
            x :float
            return: float
            sqrt:
                return: c.sqrtf(x)
```

The `case` modifier applies only to its direct children: `double:` and `float:` here are ordinary branch Structures, not variable groups. Their nested `x :double` and `x :float` remain argument declarations. `choose` considers only `case` branches in order and selects the first match: `satisfies` for Structures, or the base type for primitives.

```lmx
T :lmx type(x)
math\(choose(T))\sqrt(x)
math\(choose(type(x)))\sqrt(x)
```

`choose` returns a pointer for the next transition. It receives the current path Structure implicitly, while the name `choose` resolves in the current frame. Different owners have their own branches. The literal field path remains `math\T`; a shared type descriptor is not itself invoked. Direct `choose(T)(args)` invokes the selected target where its selection context is already established.

`type`, `choose` and `switch` accept a single value or an array of values. `switch(name)` and `switch(names)` select by branch names; `choose` uses type admission. Ordinary actual boundaries remain intact. Separate computed path steps and one call with an array are not substituted for each other during parsing.

```lmx
dispatch(methods, code, args)
```

For repeated `case` groups with same-name method `code`, `dispatch` selects a variant using the supplied data, invokes it and returns the call result. `code` is passed as the selected method name and `args` in the DATA role. A `dispatch` result is not a transition index and is not inserted in a path to obtain a variant pointer.

<a id="graph-field-occurrences"></a>
#### 13.1.1. Counting named occurrences

The index counts fields with the selected name. Two fields named `7` leave the numbering of the `int` fields unchanged.

```lmx
S :@ (
    field :int 10
    7
    field :int 20
    7
)
i :size_t 1
selected :int S\(i)field
```

S has two fields named field and two named `7`. Each name’s occurrences are counted separately from zero. `S\(0)field` gives 10; `S\(i)field` gives 20 at i = 1. After DATA declarations `i :float`, `a :int`, `b :int`, `a :int`, reaching CODE `i :int 5` creates a second i place. `(0)i` is float, `b := (1)i` gives 5, and `b := i` is ambiguous. Expected type and writing do not select an occurrence without a number.

<a id="node-context"></a>
### 13.2. Lexical scope and the current call

A leading `\` selects the lexical scope above the running method: `\field`. It remains the same throughout the call, including nested control bodies. The names `node` and `up` themselves are ordinary user names. The name after the leading `\` is found as a free name is: in the scope above the method, then in each enclosing scope up to the root; the frame of the call is not asked. The steps after it are steps of an ordinary path.

Plain `field := value` addresses the place selected by the [binding rules](#binding-places). A declaration owned by the current call belongs to its frame; a name not declared there may refer to a lexically bound place in an outer frame. Writing a nested call's own argument does not rewrite the caller's argument merely because the methods share a header.

An explicit path `\field := value` changes the selected graph place under the operation's contract. Filling or changing an ordinary local frame does not publish it into the graph. See [assignment to frames and the graph](#frame-and-graph-assignment).

Ordinary `parent(S)` reads S's structural parent. It is not a path pseudo-field and does not replace the lexical root `\`. The DATA of an executed Structure C is `parent(C)`; `data` and `code` name roles and create no hidden header fields.

Every call owns its inputs, local places and result. [Accepted declaration forms](#declaration-arguments) and attached bodies use the receiving call's places; a nested control body does not itself create another activation.

Repeated execution of one source record is allowed. Different declarations at the same level remain distinct occurrences. A genuinely nested declaration owns its place and shadows an outer one; root preparation does not raise branch declarations into the source DATA. [Declaration levels](#shadowing-levels).

<a id="header-receivers"></a>
<a id="parent-receiver"></a>
### 13.3. Instance queries

A Structure, including an Array, has the primary header `parent/length/storage`. Native descriptors are in call tables; capacity is separate and applies only to dynamic Arrays.

| Call | Result | Without an explicit argument |
| --- | --- | --- |
| `parent(S)` | S's lexical parent, or 0. | `parent(D)` |
| `length(S)` | Immediate field or element count. | `length(D)` |
| `sys.storage(S)` | Element-storage pointer. | `sys.storage(D)` |
| `sys.native(S)` | Native descriptor from call tables, including signature variants; 0 if absent. The query does not call it. | `sys.native(D)` |
| `sys.capacity(S)` | The current capacity of a dynamic Array, at least its length. Fixed Arrays have no capacity. | `sys.capacity(D)` |

Here S denotes a supplied Array value or an already obtained Structure reference, and D is the current launch's DATA. Nested control bodies do not substitute another default DATA, and an explicit-argument `call` does not replace it. The program’s root entry, R0, has no DATA from which to supply a default D. A query on CODE needs an explicit reference to that code.

`length(S)` counts everything retained immediately in S: a comment and a Mix mark each count as one, as a field does.

These are method calls, not header pseudo-fields in a path. `D\length`, `D\parent`, and `D\storage` select written user fields with those names. Repeated names use ordinary occurrence selection. The path `\field` starts in the method’s lexical scope.

<a id="get-descriptor"></a>
### 13.4. Addresses of an instance header

For an ordinary Array/Structure `S`, `sys.descriptor(S)` returns a Structure holding addresses of S's three actual header fields, in the order `parent`, `length`, `storage`. Their machine address types are `Lmx **`, `size_t *`, and `void **`. The colon spelling has the same contract; omission selects current DATA.

If the result is `d`, `(d\length)@ := n` writes S's actual length field, whereas `d\length := p` changes the pointer stored in d. The returned addresses are live addresses, not copies or proxies. They do not extend S's lifetime or transfer ownership. A direct length write does not allocate element storage or relax a fixed Array's size invariants; coordinated dynamic changes use `sys.resize`.

The result covers only the three primary fields. It exposes neither type/shape metadata nor capacity and native-table entries, and does not allocate another Array descriptor.

<a id="system-indexof"></a>
### 13.5. Finding an occurrence

`sys.indexof(field parent)` returns the physical index of a unique immediate occurrence of `field` in `parent`. An absent field or more than one occurrence is an error.

`sys.indexof(field index parent)` instead selects the zero-based occurrence number `index`. If the same reference occurs at physical positions 2 and 5, occurrence 1 returns 5. Lookup uses reference identity, not an equal name or primitive value, and does not search nested Structures. Both forms require the parent argument.

<a id="system-change-parent"></a>
### 13.6. Changing a lexical relationship

`sys.changeParent(@Struct, @Parent)` receives references to two named Structures and writes only Struct's parent header. It changes neither parent's field storage and makes no copy. `sys.changeParent(@Struct, 0)` removes the parent link. A subsequent ordinary call of Struct takes its DATA from the resulting parent; existing frames do not change. Every mode, native L2 included, refuses a parent that is Struct itself or one of its descendants.

The `moveField` method moves an existing Structure to a selected element of the destination parent. It stores the Structure's address in that element, changes its `parent`, and empties its former slot. Its name and the indexes of other elements remain unchanged. The operation combines an element store, `sys.changeParent`, and an occurrence lookup in the former parent. The destination index is checked at the current execution level. Every mode, native L2 included, refuses a move into the Structure itself or a descendant.

The body address identifies the Structure and retains its native descriptor. A name belongs to an occurrence in the graph. Updating native code requires explicit compilation. Copying references preserves the parents of their targets. Deep merge sets new parent links through its shared map.

Lexical links and field order are stored in the graph itself. Changing `parent` and moving a field affect different parts of that representation, so a move updates both consistently.

### 13.7. Names, storage slots and moving a field

A system method can obtain a name from a known value address through the common value-address-to-name table. Given a graph storage slot, it first reads the value address stored there. Reverse lookup needs a scope because one name can occur in different parts of a tree. Compilation adds the graph to a catalogue whose name search returns every match. [Graph catalogue](#edit-api-catalogue).

What does `ptr` name in `ptr :@Struct @Struct`? The name `ptr` belongs to the address of the pointer variable’s value. The name `Struct` belongs to the address of the target body. These addresses differ. Two pointers with different names may point to the same target. A named pointer element of a dense array likewise carries its name at the element’s own address.

A **slot** is a position in structure storage holding a value address. If two slots hold the same address, the name table returns the same name for both. [Selecting one occurrence](LMX_semantics_guide.en.md#reference-occurrence-example) requires the containing structure and, in ambiguous cases, the occurrence number.

Through a raw view of Structure storage, `struct[5] := @newField` replaces the address stored in a slot. Graph-name lookup reads the name associated with the new stored value address; the write registers no separate slot name and the target retains its `parent`. The method `sys.changeParent` changes the parent separately. When `moveField` moves a field, its name remains associated with that value's address.

Slot-address name lookup and name registration are ordinary kernel methods written in LMX. A graph path reaches each method. The Message boundary provides isolation. The [`sys.name(NAME)`](#string-identifier) method returns the bytes of a written identifier.

<a id="string-identifier"></a>
### 13.8. Reading a written identifier

`sys.name(identifier)` consumes one written identifier and returns all of its token bytes in an ordinary variable-length `[]char`, without a trailing NUL. The name may be undeclared. The query reads no variable value, executes no initializer and calls no same-named entity.

| Input token | Returned bytes in hexadecimal |
| --- | --- |
| `x` | `78` |
| `` `x` `` | `60 78 60` |
| Two backticks | `60 60` |

Internal backtick pairs remain part of the spelling. The existing canonical-name representation supplies the bytes; the operation does not promise a fresh allocation or address identity. An inappropriate argument follows ordinary invalid-form handling. The result is one Array actual in both `f(sys.name(foo))` and `f(a := sys.name(foo))`; its characters do not expand into actuals.

<a id="assign-known"></a>
## 14. Assignment, copy and merge

Assignment changes an existing destination. Construction creates a value, while `copy` and `merge` form new containers from explicit sources. The distinction is physical as well as logical: a source field can hold an address, and replacing that address is different from changing the value it points to.

`copy` preserves target-record addresses, so new fields continue to reference existing objects. `merge` builds a deep copy using a shared map from each original object to its copy. Through that map, several references to one original object point to one copy, and cycles are preserved. These operations are explicit, not hidden stages of an ordinary call.

### 14.1. Assignment: what is actually written

For a known `left`, `left := right` requires a writable place. In CODE the operation evaluates the right side, checks admission, stores the value and yields it, preserving the declared type. Failure creates no field and changes no pointer depth. Structure names remain bound while pointers may be rebound. An unknown atom in a declaration receives the current Structure’s type.

<a id="graph-fragment-assignment"></a>
<a id="receiver-replacement"></a>
#### 14.1.1. Logical value, graph value and held address

Three destinations need separate treatment:

| Destination | Effect |
| --- | --- |
| Bare frame variable `x` | Change the selected execution place under its binding and modifiers |
| Initialized named graph field `S\x` | Change the value in that existing typed source record |
| `slots[n]` through an admitted `[]@` view of S | Replace the address held in a physical slot |

For example, with `slots :@[]@ @S`, `slots[n] := replacementAddress` changes the held address. Name lookup then reads the name associated with the new target value; the raw write does not rename either target or register a slot name. To keep S usable as an LMX graph, the replacement must address an admitted arena record. An arbitrary raw pointer or null is not automatically valid graph material.

A direct named graph store applies ordinary type admission. It does not apply execution-binding `const` merely because a const method occurs on the written path: `D\const\value := 8` can update an initialized int graph value, while bare `value := 8` is refused for a const frame binding. Immutable value protection remains a separate guarantee. Native L2 does not add the automatic type or bounds checks of the interpreter and native L3.

<a id="frame-and-graph-assignment"></a>
A source declaration `novalue :int` has no initialized payload to receive a graph store. Executing local `novalue := 5` fills the frame place and leaves the source absence record unchanged. `S\novalue := 5` cannot write a missing payload or change its absence type to int and is rejected by the translator and interpreter.

Given `i :int -1` in the graph, `S\i := 0` updates the record. A separate slot operation can replace the address of an absence record with that of another valid record. For `i :int f()` the path `S\i` reaches the retained computation. It has no ready integer payload to update.

Editing the working graph is not forbidden: no operation is refused because an edit may break the program. Editing a clone first is a matter of style, not a check. Graph editing does not automatically refresh native methods. Where changed source needs new machine code, explicit compilation and the [endturn boundary](#explicit-compilation) apply. Frame writes remain unpublished unless an explicit operation writes the graph.

The graph is written in three ways: by a path that begins with `\`, by an index, or through the lexical environment, where the first name of the path is not declared in the frame. The leading `\` is the surest. A Structure made in the frame, the result of `merge` included, lasts as long as the frame: unless it is written into the graph explicitly, it goes with the call.

<a id="regression-obligations"></a>
These distinctions also explain inspection: ordinary execution leaves written methods and groups present; copy retains original target addresses; merge preserves sharing through its copy map; and changing a logical place does not change its source declaration. Executable graph data and native methods remain the two parts of one program, without a second working program graph.

<a id="compound-assign"></a>
### 14.2. Updates and group assignment

Prefix and suffix updates resolve one complete PLACE once, retain its prior typed value, perform the selected step and make one admitted store. A field/index expression is still one destination, even if finding it has effects.

| Form | Canonical method | Result |
| --- | --- | --- |
| `++x` | `` `++var`(x) `` | New stored value |
| `x++` | `` `var++`(x) `` | Prior value |
| `--x` | `` `--var`(x) `` | New stored value |
| `x--` | `` `var--`(x) `` | Prior value |

The literal var in those method names denotes the argument slot; it is not a lookup wildcard. A failed step or admission propagates its failure without a successful partial result.

The compound operations are `+=`, `-=`, `*=`, `/=`, `%=`, `<<=`, `>>=`, `&=`, `^=`, `|=` and `**=`. Each computes with the old value and RHS, then stores to the same destination under `:=`'s rules. `a += b` has the value behavior of `a := a + b`, but that description is not a textual macro that repeats destination effects. `^` remains bitwise XOR; power uses `**`.

Numeric typing applies to all numeric types. The interpreter and L3 do not check an integer operation for overflow, as the JVM does not: the result keeps the low bits, so with `a :int 2147483647` the sum `a + 1` is `-2147483648`. Native L2 uses its machine contract. Powers, negative or fractional exponents, `0 ** 0`, numerical failures and write atomicity follow the selected numeric and write contracts.

<a id="group-assign"></a>
For `(a b c) := (c d a)`, the grouper passes one left group and one right group to assignment. The assignment consumer resolves left PLACE occurrences and right values. It obtains and retains every demanded RHS value, then checks count, shape and admission before the first store. Earlier evaluation effects are not rolled back. Matching is positional, independent of field names, and each destination occurrence is resolved once.

```lmx
int:
    α := 1
    β := 2
    γ := 3
(γ β α) := (α β γ)
```

The final values are γ = 1, β = 2 and α = 3. During Expression evaluation, the grouper removes single-element wrappers: `(((x y)))` yields `(x y)`, retaining the group as one operand. The source graph keeps every written parenthesis. A separate non-group RHS follows the assignment rules. An lmx value is grouped within the RHS; assignment reads its elements under its own contract.

A bare name of a declared Structure on either side stands for its group, so `A := B` assigns the fields of `B` to the fields of `A` by position. For two declared Structures of two int fields each:

```lmx
A:
    x :int 1
    y :int 2
B:
    x :int 7
    y :int 8
A := B
```

The final values are `A\x` = 7 and `A\y` = 8; `B` is unchanged.

Assignment to an Array or slice writes values into the destination storage. The destination keeps its descriptor, and shape and value admission are checked before the first store.

A slice and an Array of a fixed length keep their size. An Array without a fixed length gets the length of the source. Filling with a scalar and assigning a one-element Array are different operations.

Exact assignment, `:=`, requires matching shapes. The `.:` form permits **broadcasting**: repeating values along compatible axes. Right-hand axes are matched to destination axes from the right; each extent must match or equal 1. For example, a length-3 row can be repeated across a `(2, 3)` matrix. The [slice rules](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values) also explain missing leading axes and zero extents.

Optimization preserves these guarantees. The [fuse](../docs/spec/FUSION.en.md) profile combines computations without intermediate Arrays and obtains the complete result before storing. Streaming and in-place computation require their own explicit contracts.

<a id="explicit-copy"></a>
<a id="composition"></a>
### 14.3. Composing Structures: `copy` and `merge`

Composition obtains fields from explicit sources. [`copy`](LMX_semantics_guide.en.md#field-streams) takes one structural source, [`merge`](LMX_semantics_guide.en.md#copy-relations) at least two, and [`import`](#import-receiver) at least one. Pass a named Structure whole as a pointer: `copy(@Source)` or `merge(@Model @Values)`. The selected method consumes each source whole under its declared contract; simplifying Expression wrappers changes neither that contract nor the required number of sources.

| Operation | Material it supplies | Identity |
| --- | --- | --- |
| `import` | Eligible root constant declarations. | Original declarations and parents. |
| `copy` | Ordered storage entries. | New receiving slots containing the same stored addresses. |
| `merge` | Deep composition with stable model slots and appended fields. | One source-to-copy map preserves sharing, cycles, and copied parent relationships. |

<a id="import-copy-merge-identity"></a>
<a id="merge-two-forms"></a>
#### 14.3.1. Shallow copying

Copy transfers the address held in each source slot. It neither transfers the source slot's own address nor creates another copy of the pointed value record. The new slot has its own identity; the field name is read from the shared value address. Copying the reference creates no separate name binding for the receiving slot. Replacing that slot affects only it; an admitted mutation of the shared target is visible through every reference to that target.

```lmx
Original:
    x :int 5
    y :int 8

Copied:
    copy(@Original)
```

Copied receives new slots that initially hold Original's addresses. The original value records and structural parents remain the same. The `copy` syntax stays in the source graph; the surrounding namespace consumes the operation's result when its role requires it. Inspecting the source or parsing it does not perform the operation. A path from outside, such as `Copied\x`, reads what is written and does not see the result of the copy; to work with the fields of the result, take it into the frame: `c :@ (copy(@Original))`, then `c\x`.

A demanded producer of a source runs once. If it returns `lmx`, the receiving method processes that grouped value under its source or field-sequence contract. Copying an lmx value retains its target address; the target's header belongs to the actual Structure. A surrounding group collects fields without adding a deep clone.

<a id="copy-shared-target-example"></a>
##### Example. Two references to one target after `copy`

Both fields of `SharedPair` refer to `SharedValue`. Copying preserves that shared target:

```lmx
SharedValue:
    value :int 7

SharedPair:
    left :@ @SharedValue
    right :@ @SharedValue

SharingProbe:
    return: int
    run:
        copied :@ (copy(@SharedPair))
        copied\left\value := 21
        return: copied\right\value * 100 + SharedValue\value
```

`SharingProbe\run()` returns **2121**. `copied` has new slots, but both retain their original target addresses. Writing through `copied\left` changes `SharedValue\value`; reading through `copied\right` or directly through `SharedValue` gives the same 21. [Full explanation of shared targets](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#g03--copy-preserves-the-stored-target-addresses). A pointer field is a record with a value of its own like any other, so the assignment `copied\left := @Other` changes the shared pointer record: `SharedPair\left` leads to `Other` after it as well. To turn the copy alone, replace its slot or take `merge`.

![After the write through copied\left the same record is visible via copied\right and SharedValue.](figures/LMX_semantics-twopaths.en.svg)

<a id="stream-or-group"></a>
#### 14.3.2. A merge's model and result order

The first source of one merge supplies the model layout. A later compatible named field replaces its matching model slot; unmatched fields append in source order. The name is read from the resulting value address, and replacement preserves the field position.

```lmx
Replacement:
    y :int 9
Combined:
    merge(@Original @Replacement)
```

This replaces the model's y within one composition. Repeated named fields may coexist in the surrounding graph, including an occurrence outside the merge. An ambiguous reference uses an explicit occurrence prefix.

Existing destination fields are never an implicit source or model. Two separate merges remain two operations. Source arity and output field count are independent: one empty Structure is still one source for copy; no source or several sources violate copy's arity.

The receiving operation incorporates the supplied fields into its sequence or namespace. As an Expression, the result follows the [common grouping rule](#expression-structural-grouping); as DATA, it follows the data contract. The source graph is preserved. Pass a complete result as `@Combined`. A group of pointers can also be one argument if the operation accepts such a group. A path from outside, such as `Combined\y`, reads what is written and does not see the result of the merge; to read a field of the result, take it into the frame: `m :@ (merge(@Original @Replacement))`, then `m\y`.

<a id="written-group-per-execution"></a>
A group written in code as an expression makes a Structure of the frame after the written text when the code runs; the text in the graph does not change. This is how a source of `copy` and `merge` is written: `copy((value :int 0))`, `merge(@Leaf, (value :int 2))`. Unless published explicitly, what is made goes with the frame.

<a id="merge-graph-copy"></a>
#### 14.3.3. Deep copying with one map

Merge copies the complete used graph, including required references and lexical chains to a zero parent. One shared map covers all sources and fields, so one source target becomes one copied target and cycles remain cycles. Parent links and internal references use that same map. Required copied ancestors do not become extra visible result fields.

If Holder contains a reference to Model, `(merge(@Model @Holder))` directs the copied reference to the established copy of Model. It does not retain the original mutable Model or create a third independent copy. An ordinary `Struct1: Struct2` contains a reference occurrence, which is copied as a reference relationship rather than treated as a textual subtree.

The group collecting the result is an ordinary LMX Array. Its slots differ from those of copied lexical owners, even when references in both reach the same nested Structure. To update a copied method's state, select its actual copied DATA or lexical owner; replacing a slot in the output group changes that slot alone. An assignment by a path, such as `m\link := @Other`, replaces no slot: it changes the copied record, and a method of the copy sees the new value. Receiving the fields into another DATA namespace preserves the method’s parent and lexical scope.

Mutable used graph material receives distinct storage, with two retention rules:

- A reusable native implementation is a terminal machine implementation, distinct from mutable callable occurrences and their data.
- A branch qualified both `independent` and `immutable` retains its original physical reference after immutable preflight. Its root has no external lexical parent. `const` may also be present but is not required for this retention. A label, one qualifier alone, or zero parent alone is insufficient; failed qualification is refused rather than disguised by a copy.

Source ownership, protected-branch access, and lifetime remain applicable. Arbitrary raw pointer arrays are not assumed to be valid LMX graphs. The copying map does not capture caller frames, bind arguments, create defaults from a checked template, or alter dynamic-input priority.

#### 14.3.4. Parents, methods, and returned references

`sys.changeParent(@Struct @Parent)` explicitly changes the existing target's parent, and all its aliases observe that change. `moveField` keeps its separate move contract. Copy leaves parents intact. Merge assigns parents to new copies through its map without modifying source parents.

After `copy` the method uses the original header. Following `merge` a copied method uses its copied parent and lexical owner. Storing a pointer in a new container preserves the method’s lexical scope and DATA. Each call creates its own input places.

<a id="factory-reference-result"></a>
A returned structural or callable pointer preserves its target and lifetime. When the caller consumes an lmx result as a value, common Expression grouping applies, including simplification of single-element wrappers; a callable returned as the established pointer type is invoked explicitly.

A copied declaration may supply its actual callable's default, while matching a named signature copies no default from the signature template. Explicit zero remains a supplied value. Local data reachable through the result follow the [automatic storage rule](#method-reference-assignment).

Copy and merge do not compile native variants, register machine entries, or extend stack lifetimes. Each method retains its own named failure and access/admission checks; a later refusal does not roll back already completed effects. Import's root-constant filter does not remove mutable fields from copy or merge.

<a id="field-stream-observations"></a>
#### 14.3.5. Choosing the operation

Use copy when new slots should continue to address the existing records, including their sharing and cycles. Use merge when mutable records and their required lexical relationships should be duplicated together. In either case, distinguish replacing a container slot from changing a shared target reached through it. This distinction determines which aliases observe a write and which DATA a stored callable will use.

<a id="methods-and-programs"></a>
## 15. Methods and cooperating programs

Functional methods operate on values and signatures; tables hold query data; Messages define ownership and execution. Mix, services and live editing use these mechanisms.

<a id="functional-receivers"></a>
### 15.1. Functional methods and containers

LMX's functional, structural, sequence, Pattern, and numeric methods belong to one kernel. Application code calls `map`, `partial`, `bracket`, and the other public names directly. Public callable names use lower camel case; symbolic operands and type or source-group names keep their own conventions.

The source group `fun\const` contains constant export declarations. Kernel preparation includes them through ordinary namespace composition, preserving each callable's actual owner and DATA. A collision can use its real qualified path through const. Explicit imports of other example groups remain ordinary namespace composition.

These operations support runtime-constructed requirements and Structures through normal calls and admission. Arity is finite but is not limited to a fixed list built into an adapter. Native execution implements the same dynamic contract. Familiar names describe the stated LMX behavior: foldl is strict and sequential, bracket supplies its stated synchronous cleanup, and Message remains the concurrency boundary.

#### 15.1.1. Values and reference sequences

A Structure serves as a sequence of `@` entries through ordinary length and indexing. Captured prefixes, argument-record vectors, lists, selected fields and accumulated results use it directly, retaining a single store of slots. An empty Structure is a valid sequence.

A dense Array is passed to a universal method through `@`, preserving the type and layout of its T elements. No intermediate reference Array is needed. Argument adapters and Pattern builders use the same access mechanism.

The ordinary library call `record(x)` retains the prepared record of x under the contract of `FxRecordOperands\record`. It is not a separate built-in syntax. A unary operator spelling requires explicit registration and adjacency; there is no fabricated right operand.

Capturing a primitive preserves its value and ordinary typed representation beyond the producing activation; capturing a reference preserves target identity and its existing lifetime constraints. Type information is represented by TypeRef. The value can have any admissible type; int is used, among other things, for indices, lengths, flags and predicates.

A **callable factory** is a method that constructs and returns another callable Structure. curry, partial, flip, compose and uncurry work this way: the constructed object retains exact input and result requirements. The factory's `@` result means a pointer to that object; it does not change the result type of a future call to it. Capturing all inputs produces a **thunk**: a delayed callable with no arguments, including for a procedure. A final result that is itself a function is returned as a value.

For example, a [window event](reading/gui.en.md#reading-content) handler could remember in advance which [LMX Commander](commander.en.md) panel should receive a command. When the event arrives, only the command itself remains to be supplied. [Partial application](#adapter-behavior) can produce that handler interface.

Universal `apply` and container operations return a pointer to a typed result record. Ordinary consumption extracts a primitive when needed. A procedure yields an explicit void outcome, distinct from null, empty sequence, and uninitialized primitive. Type inspection uses the type description without reading absent value bytes.

Generic calls preserve ordinary target selection, admission, conversions, DATA, ownership and failures; a raw address alone is insufficient for a call. A generic helper cannot change its static failure list for every target, so it uses `FxCallFailure` carrying the original failure name and data.

A wrapper built for the target's exact contract preserves the target's declared failures through a generated call or a handler that rethrows the original failure. The interfaces differ in the failure list exposed to their callers.

#### 15.1.2. Maybe, Result, List, and Bounce

Maybe stores a presence flag, present, and a reference to the value record. Result stores a success flag, ok, and a reference to either the successful value or the failure reason. Calls to `some(x)`, `ok(x)`, `err(x)` and `done(x)` obtain x once through the Message’s conversion context and preserve its complete type. The result has the declared container type, including `@FxMaybe` or `@FxResult`.

Missing input is rejected. Zero, null, empty string, and empty Array are present values. `err(x)` is a value rather than a thrown failure.

The ordinary call `bind(m, f)` and operator form `m bind f` use one contract. Its meaning depends on the container family. For Maybe and Result, processing stops at the first None or Err and preserves the reason. For a sequence, `bind` combines one level of results into a new `[]@`.

[Maybe](operators/maybe.en.md) records whether a value is present. [Result](operators/result.en.md) can also carry the reason for failure. If a [configuration file](reading/configuration.en.md#reading-content) omits the window width, a default may suffice. If the field contains a word where a number was expected, it helps to show the user both the error and the field name.

A failure thrown by the called f is passed as `FxCallFailure`; it is distinct from the stored values None and Err. The concrete method is selected under the complete receiving contract. Shared physical Structure and Array layouts are insufficient: ambiguity is reported without trial calls.

List is the ordinary reference sequence. Bounce describes one step of a deferred computation: `done` stores the finished result, while `more` stores a nullary callable that continues the work. Trampoline invokes these continuations in turn until it receives `done`.

If a continuation needs values, `partial` binds a finite set of typed arguments to it in advance. The final result, including a callable, is passed to the consumer as a value. Containers belong to their Messages; parallel work follows the ordinary message mechanism.

#### 15.1.3. Method catalog by purpose

The tables collect the contracts defined here. [The full core inventory](../docs/spec/CORE_FUNCTIONS.md) and [method catalog](../docs/spec/patterns/LMX_Fn_Receivers/CATALOG.md) provide source locations. Configuration values, structural models, and failure names are data; reading one of their names does not imply a call. In the schemas below, T and T0…Tn denote value types, R the result type, N the input count, and F a supplied callable.

##### Reflection and callable construction

| Method | Contract |
| --- | --- |
| `types` | Canonical TypeRef for each selected field, returned as a reference sequence. |
| `names` | Canonical `@[]char` pointers to name strings. An anonymous field has an uninitialized pointer: it retains the type but contains no string address. |
| `signature` | Reflect the ordinary positional call description. |
| `->` | Construct that signature kind from full TYPEs, with ordered inputs followed by result. |
| `record` | Retain a prepared value record through the ordinary call `record(value)`, without dereferencing its payload. |
| `apply` | Call with an arbitrary actual-record vector; return a result record, including explicit void. |
| `curry` | Build unary stages for any finite arity, preserving each stage's exact input and the terminal result. |
| `partial` | Capture a prefix of length 0..N and retain the exact residual signature; a full prefix yields a thunk. |
| `uncurry` | Use an explicit full flat contract and permitted stage failures; preserve a callable final result. |
| `flip` | Swap the first two positions of N≥2, including their full types and policies. |
| `permute` | Reorder any finite interface and its actual positions together. |
| `compose` | Construct a callable whose inner accepts arbitrary arity and whose outer consumes its one result; preserve final R. |
| `pipe` | Pass one whole typed value through the selected stages and return the exact final result. |
| `identity(T arg)` | Return `arg` with declared type `T`. The type may be passed first, as in `identity(type(x) x)`; where the call does not pass it, the translator supplies it, as in `identity(x)`. |
| `fix` | Turn F(self, T0..Tn)→R into T0..Tn→R. |
| `adapter` | Relate arbitrary external/internal arities under an explicitly supplied new exact contract. |
| `overload` | Use explicit pure predicates to select exactly one branch under the full external signature. |
| `predicate` | Keep arbitrary inputs and normalize the ordinary int Boolean result. |

##### Wrappers and controlled repetition

| Method | Contract |
| --- | --- |
| `lazy` | A typed nullary thunk caches its first successful result. |
| `force` | Make a nullary call and return its typed result record; direct thunk() keeps its declared R. |
| `once` | Support any arity/R; reuse first success while allowing retry after failure. |
| `memoize` | Cache within one Message using explicit key-vector equality. |
| `repeat` | Call count times with an arbitrary typed actual vector and collect result records. |
| `runUntil` | Carry a state record through repeated steps, evaluating each step before the predicate. |
| `retryCall` | Retry for a finite attempt count; retain declared failures in FxCallFailure. |
| `bracket` | Acquire any resource, run an action with arbitrary additional inputs, and release through finally; preserve the action result contract. |
| `recover` | Keep the exact signature; handler(name, payload, actualVector) produces R. |
| `guard` | Keep the exact signature with a precondition over its actuals. |
| `contract` | Keep the signature with pre(args) and post(args,result), or post(args) for void. |
| `trace` | Preserve arbitrary typed arguments, results, and void distinction in ordinary events. |
| `retryPost` | Perform Message-owned bounded retry, including timeout policy, cancellation policy, and late-reply draining. |

##### Sequences, selection, and structure composition

| Method | Contract |
| --- | --- |
| `map` | Apply a callback to each element of a universal sequence using ordinary argument admission and defaults; return a reference vector. |
| [`mapMany`](operators/seq.en.md#map-many) | Pass one element from each sequence to the method. Stop at the end of the shortest sequence. |
| `filter` | Select stably with an int predicate while preserving actual dense/reference storage profile. |
| `foldl` | Fold strictly from the left with arbitrary accumulator, item, and result records. |
| `scanl` | Return the initial value and one accumulated record after each element; accumulator type is unrestricted. |
| `zip` | Form typed-record pairs up to the shorter input length. |
| `zipWith` | Use a binary callback with arbitrary types and collect result records. |
| `traverse` | Return Maybe of a direct Structure record vector; stop at first absence. |
| `transpose` | Turn the rows of a rectangular sequence into columns; row and column counts are not fixed. |
| `groupBy` | Use typed keys and explicit equality; preserve group and member order. |
| `range` | Build a dense int range with excluded stop and checked extent. |
| `slice` | Validate a half-open selection and preserve the actual storage profile. |
| `reverse` | Make a reversed outer container, retaining referenced targets. |
| `concat` | Concatenate one level into the same dense T profile or an ordinary reference Array. |
| `compress` | Use a same-length int truth mask for stable, profile-preserving selection. |
| `any` / `all` | Call predicates in order, stopping at first true / first false respectively. |
| `index` | Return Maybe of the first matching int index, or none. |
| `count` | Count accepted elements in source order. |
| `findFirst` | Return the first accepted typed element as Maybe, stopping there. |
| `sort` | Stable nonmutating sort with explicit three-way comparator and preserved actual Array profile. |
| `unique` | Stable first-occurrence selection with optional `same=0`; keep actual outer profile and first representative. |
| `select` / `omit` | Select or omit using actual types while preserving dense/reference profile. |
| `reorder` | Apply a full checked permutation of fields of any value types. |
| `rename` | Copy the graph once, then update canonical field names. |
| `project` | Copy selected fields together with one shared graph-copy map. |
| `defaults` | Combine the supplied source values with `merge(fallback source)`; an existing field in source takes precedence even when uninitialized. |
| `diff` | Build an identity-vector patch, not a deep-payload comparison. |
| `patch` | Prevalidate that identity-vector patch and apply it in a fresh container. |
| `bindFields` | Supply DATA defaults through merge without deleting residual input positions. |
| `derive` | Use ordinary merge composition. |
| `composeData` | Merge the actual parent's DATA with an explicit overlay. |
| `allOf` | Combine a finite predicate sequence, preserving input places and short-circuit order. |
| `equalFields` | Compare ordered sequences; optional `same=0` selects scalar or default recursive comparison. |
| `between` | Prepare inclusive bounds as an operand using ordinary comparison types and priority. |
| `iterateUntilStop` | Execute admitted declaration DATA and body with live receiving places; source Stop ends the loop. |

##### Presence, result, and continuation values

| Method | Contract |
| --- | --- |
| `some` / `none` | Present Maybe with any typed value, including null, or explicit absence. |
| `ok` / `err` | Successful Result carrying a typed value or failed Result carrying a typed reason. |
| `bind` for Maybe | Feed the actual payload to the next callback; preserve absence. |
| `bind` for Result | Continue a typed success chain; preserve failure. |
| `list` | Shallow-copy a universal sequence into a reference vector. |
| `bind` for sequence | Concatenate one output level into a new `[]@`. |
| `done` / `more` | Terminal Bounce with a result record, or a saved nullary continuation. |
| `trampoline` | Advance Bounce until done without executing a callable final result. |

##### Mutating ranges

| Method | Contract |
| --- | --- |
| `replaceRange` | Preflight, perform overlap-safe replacement, and return the same target descriptor. |
| `splice` | Perform the same mutation and return removed elements in a fresh outer container of the target's actual type/storage profile. |
| `append` | Fix source values before writing and return the same target. |
| `insert` | Use replaceRange at one position and return the same target. |
| `deleteAt` | Use replaceRange with no inserted values and return the same target. |

##### Text and Pattern operations

A **Pattern** is a value describing a text-matching condition. Its builders combine conditions through ordinary LMX operations; a string literal specifies literal text without an implicit regular-expression parse.

`then`, `|`, `times`, `atLeast` and `atMost` each have one left and one right argument; suffix optional has only a left argument. Depth follows the [common operation template](#expression-structure-parent-guard). For example, `P then Q then R` is a chain of two binary operations.

| Methods | Contract family |
| --- | --- |
| `literal`, `oneOf`, `noneOf`, `within`, `satisfy`, `boundaryOf`, `sameAs` | Primitive text-pattern builders. |
| `then`, `choice`, `repeated`, `atomic`, `capture`, `ahead`, `notAhead`, `behind`, `notBehind` | Ordinary Pattern combinator builders. |
| `utf8Text`, `byteText` | Explicit text profiles. |
| `matchAt`, `find`, `eachMatch`, `contains` | Pattern matching/search methods under their selected text contract. |
| `wholeMatch` | Maybe of Match covering the entire source. |
| `matches` | Int 1/0 for that whole-source condition. |
| `hasPrefix` / `hasSuffix` | Int 1/0 for a permitted candidate at the corresponding source boundary. |
| `matchedSpan`, `matchedValue`, `captureSpans`, `lastCapture`, `captureValue`, `captureValues` | Match and capture access methods. |
| `replaceFirst`, `split` | Text transformation methods under their declared contracts. |
| `replace` | Produce new text without mutating the source. |
| `then`, `times`, `atLeast`, `atMost`, `optional` | Pattern operators with ordinary `left` and `right` arguments according to the operation’s form. |

<a id="range-replacement-results"></a>
#### 15.1.4. Mutation and returned values

`replaceRange(target, begin, end, values)` replaces `[begin,end)` and returns the same target. `splice` changes the same range but returns the removed elements. Bounds, size and element admission are checked before mutation. Overlapping insertion values and the removed result are saved before the first write or resize. The writes call no user converter or callback. These guarantees do not imply rollback of earlier effects or rollback on resource failure.

For a dense `[]T` target, the removed result is a fresh dense `[]T`; for a Structure or `[]@`, it is a fresh `[]@` of the original references. The snapshot is shallow: outer slots are independent, while targets, element requirements and lexical parents are preserved. Empty removal returns an initialized empty container of the same profile. `append`, `insert` and `deleteAt` modify and return the original target.

Text `replace(source, pattern, replacement)` instead produces fresh text. These names use ordinary call selection without an extra dispatcher.

<a id="pattern-boundary-predicates"></a>
#### 15.1.5. Testing text boundaries

`hasPrefix` accepts a Pattern or literal text and returns 1 exactly when a permitted candidate starts at 0. `hasSuffix` returns 1 when a permitted candidate at any valid start ends at source end. `wholeMatch` and matches retain their whole-source contracts.

Suffix search includes overlapping starts and later alternatives at the same start. On `ab`, `literal("a") | "ab"` can succeed through the second alternative; on `ababa`, literal `aba` succeeds from position 2. The last nonoverlapping find/eachMatch result is therefore insufficient. Explicit atomic restrictions still apply.

Empty matches at a relevant boundary are valid. Anchors and lookaround retain whole-source context; testing neither reverses nor slices the text to change it. Declared and system failures remain failures rather than false predicates.

<a id="receiver-acceptance"></a>
#### 15.1.6. Cross-cutting method guarantees

A named signature and a TYPE-token signature are compatible when their requirements match. Formal input names do not affect this; type order, input count and result R are checked. Nullary calls, procedures, Structure results and callable results retain their requirements through storage, return and adapter construction.

The same observable behavior applies across native → native, interpreter → native and interpreter → interpreter calls. Captured states stay independent where the operation requires it. Arity is finite, but the adapter does not restrict it to a predefined set of variants. A wrong arity is rejected before the target runs. A returned result keeps its valid lifetime after the factory finishes.

Method composition preserves these properties:

| Methods or values | Preserved property |
| --- | --- |
| Collections | Element, accumulator and result types may differ; empty sequences are valid. |
| Maybe and Result | An empty string is present; none differs from some(0); a failed Result retains a typed reason of any admissible type. |
| `zip` | The result is limited to the shorter input's length. |
| `transpose` | Empty, rectangular and ragged inputs remain distinct. |
| `diff` and `patch` | Record identities are compared. |
| `rename` | Absent, empty and repeated names follow the copy and parent rules. |
| `bracket` | Acquire, action and release failures are covered, including simultaneous action and release failure. |

Local retry, once, lazy, and memoize create no new executing Message. Asynchronous work uses Messages and HTTP where selected; a blocked current turn cannot wait for its own future reply. Posting a whole owning method can run a synchronous helper asynchronously, while cleanup still limits resource lifetime and timeout remains separate from cancellation.

For element-wise assignment, `(a b c) := producer()` lets the selected operation consume the returned Array’s corresponding elements without an extra `copy`. An ordinary Array result is one VALUE; an lmx result undergoes common Expression grouping and is read under the assignment contract. Explicit `copy` is used when new receiving slots should retain the existing value addresses.

<a id="receiver-name-sources"></a>
Names distinguish the operations: `replaceRange` returns the mutated target, `splice` returns removed elements, and text `replace` returns new text. `runUntil` and `retryCall` are callable operations beside control `until` and `retry`. Each LMX method's contract determines evaluation order, failure handling and resource lifetime.

<a id="unified-core"></a>
### 15.2. Adapters and common call rules

Adapters create ordinary callable Structures and use the common rules for types, grouping and argument passing. A Frame head may be a compound expression: an Array declaration, for example, specifies an element type and extent expressions. That head is resolved as a whole; each word name keeps its canonical string.

Dense Arrays, reference sequences and byte storage retain their layouts and requirements when passed through an adapter. A constructed or edited graph can be interpreted directly; native compilation is explicit. See the [shared type, sequence and Pattern reference](../docs/spec/CORE_SEQUENCES_REGEX.en.md).

<a id="adapter-behavior"></a>
#### 15.2.1. Preserving the chosen callable's inputs

An adapter is a callable that arranges a call to another target F, for example by binding some of its arguments in advance or changing their order. Preserving behavior requires more than the signature's types: it also needs F's actual input declarations, including defaults, requiredness, `context` permissions, positional mapping, implicit-binding names and computed-description contexts. Defaults from another compatible model do not replace F's defaults.

For unchanged positions the adapter keeps ordinary input behavior. `partial` applies it to residual positions after accepting its prefix. `flip` and permute move each declaration's policy with its type and position. An adapter's interface is positional; implicit binding still uses the original candidate's names.

A wrapper follows the [usual binding order](#binding-autofill). An explicit argument overrides the initializer. An incompatible argument rejects the call. An omission preserves an existing value, a deferred default or a binding to active lexical DATA. An input marked `context` may then obtain a value from the caller. With no source, the place stays uninitialized.

Explicit zero, `nil`, a null pointer, an empty Structure and an uninitialized value all differ from omission. Thus `required` checks that an argument was actually supplied to this call. DATA checks on entry and CODE checks when execution reaches the operation.

Partial application supplies some arguments in advance. Suppose the default for `y` in `F(x, y)` depends on `x`. After `partial(F, prefix := [5])` the public signature lists only `y`, while the target activation retains `x` with the value `5`. Local factory fields of the same name do not affect the calculation. One bound argument is written in square brackets, since parentheses around one expression do not change it. [Assignment within an actual expression](#assignment-in-actual).

Why leave some inputs open? In [the drawing lesson (in Russian)](textbook/textbook.ru.md#bound-angle) one method multiplies an angle by a side number. Binding 90° or 120° gives two functions. Each needs only the side number.

A deferred default retains lexical references, the `\` environment, the actual DATA and other places of that activation. Building the adapter, inspecting the signature, checking `satisfies` and preparing an unused branch all leave the default unevaluated. The wrapper also avoids reading an unused optional input merely to fill a general argument vector.

Declaration actuals preserve their complete Structure and ordinary namespace substitution where admitted. A ready primitive prefix is accepted by value; a reference prefix retains its target. Neither requires deep-copying referenced objects or prematurely evaluating stored declarations.

Adapter autofill uses the current call’s permitted context. Own inputs remain own places, while a transparent binding to a caller place preserves immediate writes and the source’s `context` permission. A refused write concerns the place already selected; it does not change the source selection.

An empty partial identical to F uses F as its reference behavior and may reduce to F when its interface permits. Other wrappers specify their real binding point. They cannot pretend an A→B→C chain is a direct A→C call when B created no transparent link and ordinary fallback gives C its own value.

Captures obey existing lifetime rules; hidden copying cannot repair an ended activation. Collecting requirements in advance is subject to the [general optimization rule](#binding-fallback). The adapter keeps no global environment snapshot.

A factory supplied only types has no original F from which to inherit defaults or names. Its declarations specify `required` for an obligatory argument and `context` for caller lookup. Each permission must be explicit.

<a id="adapter-wrappers"></a>
#### 15.2.2. A wrapper's own behavior

Wrappers preserve input semantics while performing their declared additional work:

| Wrapper | Additional work and retained boundary |
| --- | --- |
| `partial` | Accept the explicit prefix at construction; later calls remain independent, with residual defaults deferred. |
| `flip`/permute | Apply the declared permutation, preserving results, exits, and links. |
| `once` | Prepare explicit actuals on every call; cache first success, retry after failure, and skip F on a hit without forcing omitted defaults. |
| `guard`/contract | A predicate may demand a value, run its default, and reject the call; post may consume a result. The wrapper adds no other reads. |
| `trace` | Emit ordinary enter/return/leave-without-result events; sink actions and failures follow the declared policy. A passive sink does not force defaults. |
| `memoize` | Key computation and sameKey are explicit observations; F failures are not cached. |
| `compose`/pipe, recover, predicate, fix | Perform their stated composition, failure handling, result transformation, or self binding while retaining applicable outer/residual input policy. |

A trace event can represent presence and unevaluated state with ordinary data. It need not pretend every omitted argument already has a value. A sink deliberately demanding a deferred value follows a separate checked action and lifetime.

`memoize` specifies which positions/states form a key, when values are read, and when the key is fixed. Omission, defaults, and autofill participate according to that policy. Two different accepted values cannot produce a hit merely because both calls wrote no actuals. The key read has observable cost and effects where its contract allows them.

`curry`'s stage-by-stage acceptance and retryCall's repeated provided snapshot remain part of those operations. Generality does not remove staging, caching, or an explicit snapshot contract.

<a id="uncurry-contract"></a>
#### 15.2.3. Uncurrying an exact chain

`uncurry(curried, contract, failures)` turns a chain of one-argument calls into one call with a flat input list. contract supplies N complete input requirements and a final result R or no result, void; failures lists the stages' permitted named failures. For N > 0, exactly N one-argument stages run. For N = 0, the original no-argument target is called once; N = 1 also makes one call. A Structure or function obtained at the final stage is the result R and is not automatically called again.

Construction neither calls stages nor probes dummy inputs/defaults to discover them. Each stage keeps its actual full result requirement. Where the next stage is known without execution, its description can be retained. Where it depends on a value or branch, analysis continues after the preceding result is actually obtained.

Calling the uncurried U follows ordinary flat-actual preparation and context. At each reached stage it obtains the callable's contract without executing its body, prepares and admits the unary actual at the corresponding position, then calls it. A nonfinal result supplies the next stage, whose full signature/model is checked when reached.

An unusable intermediate or incompatible input/result causes ordinary refusal there, before later bodies. A declared stage failure keeps its name and payload; implicit failures are not hidden as user Result values.

Each stage preserves its declared result type. Complete signatures, structural models, element types and qualifiers undergo ordinary admission, including compatible narrower results. For N > 0, each stage accepts one argument.

Prepared-value stage behavior can be compared with a manually written chain. Flat argument expressions may execute at different moments from nested source calls, so their effects follow the ordinary flat-call order. Deferred defaults stay deferred under the adapter rules.

<a id="uncurry-observations"></a>
`uncurry` additionally preserves exact callable or modeled Structure intermediates, value-dependent next stages, arbitrary finite N, every failure position, and the final callable as data. Its factory does not run stage counters. A stage surviving wrapper construction must have a valid lifetime; calls from the interpreter into native code and later graph edits use ordinary entry validity.

<a id="adapter-architecture"></a>
#### 15.2.4. Generated callables use the ordinary runtime

A generated callable remains an ordinary owner → DATA → CODE structure with actual parent links and Message-owned state. Each argument is read under the selected input role. When it is evaluated as an Expression, the common single-element wrapper rule applies, including to computed lmx; NAME, TYPE, DATA and WHOLE retain their own contracts. Demanded effects occur once. If the object is created through text, the generator preserves that structure under the common [boundary rules](LMX_grammar.en.md#levels).

The call’s working state belongs to its activation. Its local values and bindings retain their ordinary lifetimes and do not become source-graph fields.

A native implementation is installed by explicit compilation and must match the callable. Graph edits follow the [common machine-code installation rules](#explicit-compilation). A form may be shared only when its types, ownership, state and effects are preserved.

<a id="adapter-observations"></a>
#### 15.2.5. Examples of observable preservation

| Situation | Required behavior |
| --- | --- |
| In a new DATA frame, F's own x defaults to 7; caller x is 50 | F() and an equivalent empty partial use 7. Explicit 0 suppresses the default. |
| An uninitialized optional input lies on an unread branch | The adapter neither reads its absent value bytes nor rejects the input early. |
| A default records an event | Construction, reflection, satisfies, and an unread branch do not start it. A real read uses the ordinary count/order; explicit actual suppresses it. |
| One adapter is called from two permitted dynamic contexts | Each call uses its own current source, without creation-time capture or engine-name substitution. |
| An input marked `required` received no explicit argument in the current call | Failure regardless of defaults or retained DATA values. An input mark is checked before CODE; a `required` inside CODE is checked when reached. |
| A named requirement writes other names | Actuals map by position; autofill and defaults belong to the candidate. |
| Declaration actual has an effectful initializer | Its Structure, mapping, and ordinary execution moment remain intact. |
| Prefix is empty, complete, or too long | Empty preserves direct behavior; complete remains delayed nullary; invalid length refuses before F runs. |
| `once` hits its cache after an explicit effectful actual | The actual is prepared normally; F and unrequested omitted defaults are skipped. |
| `guard` reads only the first of two inputs | The unused second default is not forced by wrapper machinery. |
| `trace` has a passive sink | The event distinguishes omission/non-evaluation from a ready value. |
| `memoize` compares accepted values, omission, zero, and dynamic sources | Its stated key policy avoids false hits and never caches F failure. |

These cases also preserve original lexical and parent links, independent activations, and reference identities across several adapters. Unknown, duplicate, or excessive actuals use common selection without speculative effects. Arrays, Structures, callables, mixed primitives, and void results remain fully typed. Source-dynamic permission and own-versus-transparent places retain the distinctions in [runtime binding](#context).

<a id="registries"></a>
### 15.3. Tables, imports, and graph serialization

[Tables and registries](LMX_semantics_guide.en.md#tables-and-registries) are ordinary data Structures. The names `Table`, `Registry` and `RegistryView` describe their application roles: a table, a registry and a view of a registry. A schema describes the records, while the selected methods’ policy determines key handling, registration and lookup.

#### 15.3.1. Tables and explicit queries

In the table profile, the first column holds the row key and `columns` supplies column names and metadata. Dense data must contain complete rows: the total cell count is divisible by the column count. Missing cells are written explicitly; visual alignment adds none. An optional `source` requests a translator-profile projection. Cell contents remain data and do not become names in the current execution namespace.

Cells may contain values, keys, descriptions, policies, evidence, diagnostics, providers, or callable expressions. Table names, external column names, and row keys defined as text compare by byte length and contents. Other cells retain their declared types. Matching rows, resolving duplicates, and choosing storage follow the selected table profile.

A textual query starts from a supplied root and examines its ordered children's names. Existing physical references stay resolved. The selected policy defines query variables, unification, continuations, priorities and conflicts. A candidate undergoes ordinary admission; ranking candidates and publishing the result are separate actions. Reusing a check's result requires its stated dependencies to remain valid.

Linking selects explicit operations or construction recipes and obtains physical references. A provider, codec, or lowering rule comes from an expressed reference, configuration, or supplied Table. Replacing it is an explicit change. Directory scanning, process-wide search, and automatic publication of queried names are not part of linking. [The guide](LMX_semantics_guide.en.md#tables-and-registries) develops practical table and provider examples.

<a id="import-receiver"></a>
#### 15.3.2. Exposing constant declarations with `import`

When executed, `import` reads one or more explicit sources and exposes their root constant declarations. Its sources follow the CODE-argument contract. An `import` record may be stored in DATA, but it acts only when reached by the consumer. Root declarations follow the ordinary declaration and modifier rules, so a declaration under a modifier can still belong to the source’s root level.

An ordinary user Structure's name is intrinsically constant: it is not an assignable variable. `S := T` does not assign the name; it is the group assignment (see [group assignment](#group-assign)). A `const` primitive or reference and a root name created by `name :: signature` are also eligible. Importing a named signature does not import its declaration operator. Ordinary mutable primitive/reference places are excluded, and nested names are not lifted out of an imported Structure.

```lmx
Library:
    const: limit :int 10
    counter :int 0
    Settings:
        width :int 2

Other:
    Tool:
        value :int 3

Use:
    import: @Library @Other
```

Use exposes `limit`, `Settings`, and `Tool`, while `counter` remains outside that imported namespace. Access to `width` and `value` still goes through their Structures. The graph of Use retains its `import` record.

Import keeps each declaration's identity, contents, and physical parent. An imported method therefore uses its original DATA and lexical context. Constant naming of a Structure does not make every field inside it immutable. For example, importing a `cycles` source can expose its constant `iterate` while leaving `iteration` and `body` as inputs of cycles; a qualified `cycles\iterate` call needs no import at all.

<a id="import-model-signature"></a>
A model, its signature, and an implementation can be exposed together:

```lmx
Library:
    PrioritiesTemplate:
        name :[]char
        return: int
    PrioritySignature :: @PrioritiesTemplate
    Priorities:
        name :[]char
        return: int
        lookup:
            return: sys.priority(name)
    end: Priorities
    selected :@PrioritySignature @(Priorities\lookup)

Use:
    import: @Library
```

The three imported root names are `PrioritiesTemplate`, `PrioritySignature`, and `Priorities`. The mutable reference `selected` is not imported. The nested `name`, `return`, and `lookup` remain inside Priorities, whose DATA still belongs to `Priorities\lookup`.

Here `PrioritiesTemplate` is the minimal structural model, `PrioritySignature` is the call signature, and `@PrioritySignature` is the requirement for pointer `selected`. That pointer targets `Priorities\lookup`. By comparison, `p :@ @Model` creates an ordinary void pointer to Structure Model: the address is taken explicitly, without a named-signature match.

Sources are consumed in their explicit order. `import(@A @B)` supplies two whole sources. Demanded producers run once. Import reads computed lmx values and written anonymous groups as whole sources under its field contract. Repeated named fields remain distinct occurrences. An ambiguous reference needs a prefix. Import has no merge-overlay rule.

<a id="source-codec"></a>
#### 15.3.3. Saving the current graph with `sys.toLmx`

`sys.toLmx(@S)` receives a reference to the named Structure S and writes its current clean graph. For an [L3 Thread](#messages) it also saves that Thread arena's tables, including call tables and native descriptors. This works for any admitted L3 Thread; arbitrary Structure serialization does not silently attach external arena tables.

The text preserves enough information to reconstruct the graph: field order, empty positions (written as [skipped positions](LMX_grammar.en.md#separators)), shared references, cycles, names, typed values, every written method, Expressions and their square-bracket contents, comments, and group boundaries. Mix marks are placed at their defined source anchors. With no Mix marks, printing the graph completes the output.

Formatting spaces and line breaks may differ, but literal/comment contents and mark attachments keep their meaning. Blank lines appear only at intended complete document-root boundaries.

Names are written so that `sys.fromLmx` restores their exact bytes. A token can stand directly for its key when the bytes agree. The external name `a+b` needs an explicit string name; adding backticks would change the key. An admitted empty name, a name consisting of two backticks, and an unnamed place remain distinct. The graph holds interned name bytes; an earlier spelling can be recovered only from retained source text.

Serialization reflects the present graph. It preserves written `import`, `copy`, and `merge` even when their results have entered a namespace. Terminal primitive declarations are reconstructed from type, value, and name. Explicitly replaced source appears in its new form. Local activation values neither replace initializers nor become published fields merely because execution occurred. `sys.translate`, by comparison, produces L1 text for lowering and subsequent compilation.

System tables are also graph data and are saved under the same rules. The graph and compiled methods form [the two parts of a program](#program-representation).

<a id="from-lmx-contract"></a>
#### 15.3.4. Building and restoring with `sys.fromLmx`

`sys.fromLmx(text)` constructs a pure graph from LMX text. Ordinary source files, in-memory Message text and `toLmx` output use the same grammar rules.

The result is an ordinary value: it can immediately be inspected, composed, edited and interpreted. Edits apply directly to the existing graph. Interpretation uses this value immediately, while `sys.compile` and `endturn` perform their separate operations when explicitly called. The interpreter checks the operations it reaches; branches, deferred defaults and tests are processed as the executing operation requires them.

Restoring a graph after a restart on the same platform does not require retranslating the entire program. Saved native descriptors bind to ready binary modules and named entries for a compatible machine interface; old machine addresses are not copied. Stored L1/C paths do not replace that module-and-entry reference.

Restoration preserves both the value and its complete type requirement. Constant descriptions map to shared descriptions in the receiving process. Computed ones retain the source structure and a frame-local description. The type category governs reference transfer. A process address cannot serve as a permanent type identifier.

A fixed array still has no [capacity](#array-capacity). A dynamic array may regain a capacity equal to its length or a larger permitted reserve. Written extents survive and omitted ones stay unspecified. Attaching within the same context preserves existing references subject to ownership and lifetime rules.

### 15.4. Messages and serial execution

A Message owns an isolated graph. A **Thread** is a Message that executes; an **L3Thread** is that executing object under the checked L3 model. The runtime schedules turns for it. This language object is distinct from the operating-system worker that happens to run it.

An ordinary method call runs inside the current Message; it does not create a separate Thread.

<a id="messages"></a>
### 15.5. Messages, Threads, and serial turns

A plain letter or template may be a minimal, nonexecuting `LmxMsg`. Receiving it does not start execution: a separate operation creates a new Thread. A program writes it as `worker :@Thread sys.thread(@Counter)`; the mail manager is the default one. A Thread is admitted wherever a Message is required; accessing its additional execution fields requires the Thread type.

To follow a letter, distinguish [message creation](operators/message.en.md#base-message-operations), delivery and the recipient’s turn. In the [multiple-recipient example](LMX_semantics_guide.en.md#post-transport) one computation supplies several deliveries. A network hop adds another question: [how are the values represented as bytes](reading/binary-messages.en.md#reading-example-binary-messages-values)?

A child actor inherits its parent's conversion table. Other data and references—parent state, bootstrap settings, method Arrays, eternal branches and service references—are supplied explicitly when creating `lmx_message` or `lmx_thread`. An ordinary L3 Thread can use the same facilities as the actor that runs a launched text when given the necessary values. Sending a Message to an unrelated actor does not change the recipient's conversion table.

The template itself—the Structure an actor is created from—need not be passed piece by piece. It is copied together with everything its code uses: the actor receives its own copies of the Structures that this code names, as they are written in the graph at the moment of creation. The copy follows the [rules of merge](#merge-graph-copy); branches that those rules keep shared are not duplicated ([15.8.1](#message-construction)).

Values from the creator's frame do not enter the copy, and after creation each actor changes only its own: a write by one is not visible to the other. What is supplied explicitly is what the template's code does not name: addresses of other actors, values computed by the creator, settings.

Follow [the launch of two drawing actors (in Russian)](textbook/textbook.ru.md#actors). Both use the same `Painter` code. Each keeps its own next step, so one can draw a square while the other draws a triangle.

<a id="one-owner-one-active-turn"></a>
#### 15.5.1. One owner, one active turn

An executing Message has FIFO mail and at most one active turn. A turn consumes at most one admitted input. Different Messages may run concurrently. An empty mailbox alone does not complete a background algorithm; its execution mechanism keeps checking mail until a stopping condition.

A turn runs on one OS thread; it may move to another thread between turns. An L3 Thread may have a dedicated thread or receive turns from its parent or platform. In either case, its turns do not overlap.

Native or interpreted execution is selected for each Thread at `endturn`, not for each call. In a native Thread compiled methods call one another directly. In an interpreted Thread the interpreter executes the graph and calls the native implementation of a method where one exists. Native code never enters the interpreter. Interpreted L2 receives the same checks as L3. The call runs once in the mode of its Thread; there is no other path to retry.

Application data, management, scheduling and service state are changed sequentially by their owner, on its **execution lane**. External senders use admitted mail and control operations; they do not write the owner's application memory or add themselves to its ready list. A protocol for an individual control cell permits only the actions it defines, not arbitrary access to foreign memory. This is how the kernel and the libraries are written. The language neither tracks nor forbids a write into the memory of another Thread: a program that does it synchronizes it itself.

#### 15.5.2. The supervision tree

A parent manages its immediate children, listed in the reference Array `Thread.children`. Its scheduling policy determines their service order. Each child manages its own children in the same way.

There is no global language scheduler, shared mutable Message registry, or global management lock. A router is another Message with its own state. The actor that runs a launched text participates through the same Thread mechanism and has no extra built-in powers or special child Array.

The supervising parent of the actor that runs a launched text represents the upper element of the WorldWideMix hierarchy. This is a supervision relationship, separate from the method’s lexical link. The top object of the supervision tree has no supervising parent and gains no extra functions from that position. An external host watchdog enforces the overall subtree-close deadline and can terminate the OS process if the ordinary cascade cannot reach a safe boundary.

The initial graph belongs to the root Message. Initial settings and launch-service data can reside in the existing parent stub. When it has data to deliver, it sends an ordinary Message; it does not create root DATA or supply user actuals to R0 entry. Application designers may group document roles, cursors, pages, and notifications into Messages at a suitable scale.

<a id="addressing"></a>

<a id="memory"></a>
### 15.6. Ownership, reachability, and lifetime

Every Message owns one logical arena of mutable data, whether the Message is executing or merely stored. The arena may occupy several disjoint memory regions. Calls, blocks, handlers, branches, and retries do not create additional language-level arenas, and an L3 operation does not select an arena by argument.

Three relationships must be kept separate:

| Relationship | What it answers |
| --- | --- |
| Lexical parent | Where does name lookup continue? |
| Storage owner | Which Message retains and releases the memory? |
| Reachability | Is a live reference still keeping this value in use? |

An arena may hold several lexical trees. Transferring ownership preserves addresses and `parent`; it neither makes the new owner a lexical parent nor gives the application an implicit reference to every adopted object.

A value remains live while reachable from the Message root, active arguments, retained places, results, continuations or explicitly retained references. Reachability includes typed references, necessary lexical links and Array storage. A name’s presence in the index alone does not retain the value.

Live nodes and descriptors remain stable when storage grows. Explicit replacement of a graph fragment does not redirect existing references to that old fragment. L3 Array element references keep their descriptor-and-index meaning. A reachable returned object survives lexical exit without a hidden copy or promotion; an unreachable object gains no indefinite lifetime from having a stable address.

At the end of each turn, its outcome is determined first. Prepared outgoing Messages are published on success or discarded on failure; completed input and temporary roots are then released, followed by collection of the owner's arena. This is one local sequence of actions. An ordinary return, loop transfer, retry or caught failure does not trigger separate collection. A suspended continuation retains its references.

Once temporary roots are released, an adopted graph can be collected unless the application retained it. Qualified `independent: immutable` branches have the stronger retention described next. Failure history follows its own explicit retention policy. Destroying the Message eventually releases its remaining storage. Collection neither scans another mutable arena nor needs a global lock.

Foreign resources retain separate ownership, transfer, retain, and release contracts. An immutable identifier does not prolong the resource's life, and copy, merge, or serialization do not invent native-resource duplication. The physical allocator and collector are described in [L2](../docs/spec/L2_spec_en.md#arena).

<a id="eternal"></a>
### 15.7. Retained immutable branches and shared methods

An **eternal branch** is a sealed branch qualified by both `independent` and `immutable`. Its root has `parent = 0`; its contents and protected bindings are immutable. Its owner retains every created occurrence until the entire owning arena is destroyed, even after ordinary references disappear. It may be declared inside an ordinary body. `const` is optional, and either qualifier alone is insufficient.

The lifetime is determined by the explicit owner. An initial module owned by the actor that runs the launched text can therefore have process-long storage; the qualification does not select a global owner. Membership in the branch's physical type is represented by its ordinary TypeRef, and the sealed records remain in the owner's ordinary arena.

#### 15.7.1. Supplying shared references

Bootstrap may construct an immutable typed Array of translation-known branch references and explicitly supply it to the root Message. Such an Array provides access, but membership in it is not required for a lexically declared branch's retention. Runtime-value initialization, where allowed, occurs before publication without adding entries. Merge and Message creation neither inherit nor extend the Array automatically, and storing a reference in it changes no lexical parent.

The same ordinary Array mechanism works in any L3 Thread arena. Another Message's reference to a retained branch is an external terminal for its collector; ownership stays with the branch's owner. All references inside a published branch must themselves have sufficient lifetime. Qualification cannot make a reference to reclaimable storage eternal.

Reusable native method implementations can likewise be held in an explicitly supplied immutable typed Array. A method implementation has no lexical parent; each actual callable occurrence supplies its own Structure and context. An accompanying index is not its identity. Mutable callable occurrences and their contexts are copied normally; only the admitted reusable implementation is terminal.

Thus two constructed objects may share the same eternal E address while owning different mutable x fields. Ending either borrower does not release E while its owner retains it. Equal independently constructed branches are not automatically interned, and a physical address is not a wire identity across processes.

A later loaded module owns its own sealed ranges. Merge retains a qualifying branch's original reference and leaves ownership with that module; it does not move the branch to the actor that runs the launched text. Module unloading needs a separately specified lifetime contract.

#### 15.7.2. Moving supervision safely

Before a Message moves to a new supervising parent, every eternal-branch owner used by that Message or its descendants must remain the using Message itself or an ancestor in its new Message chain. Otherwise the former supervision chain would no longer guarantee the owner's lifetime. The check concerns `Thread.parent`, not structural `Lmx.parent` or lexical visibility.

`adopt: msg newParent` performs that supervision move. Both objects have executing Threads. Failed owner preflight raises the implicit failure `adopt` before changing either `Thread.children` membership or `Thread.parent`; ordinary `catch` can handle that name. A move satisfying the condition is allowed even when eternal branches are present.

When necessary, `independent: msg newParent` explicitly prepares the move. It copies into msg's arena only the used eternal branches whose owners would leave the proposed ancestor chain, then redirects corresponding references. One map preserves sharing and cycles; the copies keep both qualifications. Unobstructive branches retain their original addresses. This operation does not reparent msg. Failure raises implicit `independent` without partial publication. A later `adopt` repeats its normal preflight.

<a id="delivery"></a>
### 15.8. Delivery, ownership transfer, and mutation order

Admitted local Message operations use physical memory addresses. For distributed placement, WorldWideMix represents an address as a chain of tree indices. Such an address can be passed between machines; a pointer into one process's memory cannot serve that purpose.

The destination Thread owns its mailbox and mail API. An explicitly supplied delivery service resolves an address and submits a letter to mailbox admission. It neither reads the mailbox, executes the recipient, schedules turns, nor maintains child membership.

<a id="message-construction"></a>
#### 15.8.1. Transfer and construction

Delivery of an existing nonexecuting Message may transfer its storage to the receiving Message without moving the data. Its blocks join the recipient's one arena, and the old owner ceases releasing them. Lexical links stay intact. The application explicitly attaches the received root if it needs to retain it; ownership transfer is not a second independent copy.

Creating an executing Message from a template instead uses [deep graph construction](#merge-graph-copy) and a separate arena. Mutable settings are copied; admitted eternal branches and reusable native implementations retain references under the same exception as merge. Shallow slot copy, supervision handoff, transfer of stopped storage, and remote serialization remain distinct operations.

#### 15.8.2. Ordering complete operations

Concurrent arrivals have no predetermined order. Mailbox admission establishes FIFO, and consumption preserves it. No randomization or sender-clock sorting is required. Empty-check and waiting coordinate with admission so an accepted letter cannot disappear as the recipient starts to wait. Capacity, backpressure, and redelivery are explicit policies.

To mutate one value safely, send its owner the complete operation. From zero, requests `add(2)` and `add(5)` produce 7 in either admitted order. Separate read and write requests can both read 10 and both write 11. Serial turns prevent overlapping execution; they do not turn a split protocol into one protected operation or provide rollback.

Delivery success means admission. A reply protocol correlates later execution results. The core does not automatically keep each sender's last ID, suppress duplicates, retry, batch, or sort. Such behavior belongs to an explicit protocol over the same FIFO foundation.

Outgoing letters remain staged during a turn. A successful boundary publishes them in staging order; a failed boundary discards unpublished staging. Already performed graph mutations remain. Temporary-root processing and local collection follow that outcome.

<a id="lifecycle"></a>
### 15.9. Completion and supervision

For an executing Message, only user code sets `success`. The system neither sets it to 1 nor resets it to 0, including on failure. `success = 1` is sufficient to stop the Thread at the end of the turn, and the main algorithm receives no further turn. Until then the main algorithm of an actor is started again at every turn, from its ordinary entry: the end of its code ends the turn, not the actor. Local child maintenance may finish according to the implementation. A plain letter is the separate case: delivery sets its `success = 1`.

An empty inbox is not success. During execution, `running = 0` may be a stop request; one flag does not prove that storage is safe to hand off.

A child polls its parent and begins orderly closure after sustained lack of response. Forced closure from above provides an emergency path. The time after which silence counts as absence is finite for every Thread, the one that runs a launched text included. Each actor sets its own timeout, which defaults to one second; an actor whose operation may take longer sets a longer one. Between a parent and a child the longer of the two timeouts applies in both directions. Each actor sets its idle sleep period, which defaults to 200 ms. An incoming letter or a stop request interrupts sleep. Each parent services only the physical addressees in its own `Thread.children`; each child repeats that cascade for its descendants.

<a id="thread-poll-native"></a>
The same liveness mechanism applies to native execution and eventually removes a stuck or nonworking Thread and arena. This is lifecycle management, not a check on every native L2 operation. It does not repair memory, restore a graph, or make native undefined behavior a catchable `throw`. The supervision parent remains distinct from a structural parent that may be zero.

A running child can survive closure of its parent only through explicit authorized handoff to another live parent. Its arena, mailbox, and turn remain; supervision and scheduling placement change. Transferring the storage of a nonexecuting Message instead ends that source's separate life. New children created from adopted content belong to the receiving Message.

A stopped failure graph may be transferred to the parent without copying and retained as history. Successful history is reclaimed by default. Transfer requires actual stopped, handoff-safe state with no native users. Stop request, actual exit, safe transfer, and release are separate stages. An orphan policy can retain failed history until an explicit deadline; it supplies no permanent owner outside Messages.

<a id="pipeline"></a>
### 15.10. Checking an incoming operation

An explicit decoder first constructs a Message graph. Supplied references, or a query from a supplied root, then select destination, route, and receiving expression. Text and Tables carry data; neither installs a hidden environment nor grants trust.

`satisfies` checks the used fields at every nesting level explicitly accessed by Consumer and primitive compatibility through the receiving actor's conversion table. It then runs any `test` and caches the result. These are ordinary calls with their own arguments, bindings and failures. The [execution-mode rules](#admission) determine whether checking is automatic or requires an explicit call.

Authority, route, lifetime and permitted effects are supplied as explicit data. **Evidence** records confirmation of specific facts about values under a stated policy; for example, a fact may be confirmed cryptographically. The receiving expression checks the properties it needs. Evidence may be reused while its dependencies remain valid.

After checking, the plan retains the selected implementation, arguments and result destinations. The application operation has not yet run, although `satisfies` may have run its `test`. Execution calls the selected implementation and passes its result or declared failure to the next consumer.

A generator may propose zero or more Messages. Every proposal re-enters the same path. Received text carries no running frame from another actor. Work runs in the recipient's serial turn unless a separate child is explicitly launched.

<a id="thread-message-api"></a>
### 15.11. Calls carried by `post`

[`post`](LMX_semantics_guide.en.md#post-transport) describes an exchange over the Message transport. An addressed call follows the common LMX rules: select a target, map arguments and results, check admission and handle declared failures.

| Part | Purpose |
| --- | --- |
| `ask` | Explicitly addressed ordinary calls. |
| `answer` | Prepared destinations for the calls' results. |
| `timeout` | A separate setting for how long to wait. |
| `undelivered` | Handle refusal to deliver an original request before execution. |
| `unanswered` | Handle expiry of a reply wait. |
| `catch` | Handle a declared failure from the addressed call. |

The entire description, including later branches, is bound before requests are published. It creates no exported-method dictionary or enumeration of a recipient's callable fields.

#### 15.11.1. Calls, results, and waits

Each ask executes its selected callable once. Its one source result is sent to every explicitly prepared answer destination; each recipient then performs its own ordinary call. Ask and answer rows are not paired by position. Several asks remain independent executions and replies even when their result routes overlap.

A no-result callable produces no synthetic reply or application ACK. Grouping calls adds no join barrier, transaction, or retry. It requires no bulk optimization to preserve ordinary calls and their associations.

Wait state belongs to the sender, separately from the recipient API and inbox. Every wait refers to its original Message, prepared destinations, formed actuals, send timestamp, and delivery state. Two live instances of the same source post remain distinct through their original Messages. State is maintained on the sender's single lane with ordinary lifetimes; it cannot turn an expired stack frame into a handler environment or retain a stale association to a reused letter.

Before sending, arguments, signatures, result routes to answer and declared exits are checked. `satisfies` includes any `test` and uses the actor's conversion table. A reply follows the prepared route. A value-dependent conversion runs when that value is obtained. Incompatibility found before a call is a preparation error; an unexecuted method cannot issue a `throw`. Successful `satisfies` does not grant access to protected branches.

#### 15.11.2. Outcomes and timing

| Event | Observation |
| --- | --- |
| Original request cannot be delivered | `undelivered` gets its original recipient and already formed arguments. |
| Successful source result | Its original request determines the prepared answer routes. |
| Declared throw | The associated ordinary catch receives its name and payload. |
| Wait expires | `unanswered` receives the original request's data, timing, and state. |
| An already computed answer cannot reach one destination | That answer delivery's rules apply; the source call does not become an undelivered request. |

The timeout starts when the original letter is sent. Expiry alone neither cancels work, deletes routes, suppresses a late answer, nor releases a live arena. Subsequent action is user policy. A deliberate no-result call is not unanswered merely because no reply exists. Delivery-state inspection uses the mail API, and diagnostics do not reevaluate original argument expressions.

In DATA, `timeout: ms: time :int 500` gives the path `timeout\ms\time`. In CODE the same headed form calls `timeout`. Nested descriptions follow ordinary admission and binding rules. A handler’s input `time` and the setting `timeout\ms\time` remain distinct sources.

#### 15.11.3. One mail mechanism

`post`, `send`, and `receive` share one inbox and one publication/ownership mechanism. Direct receive supports address filtering, obtaining all available mail, and its `0` end marker. Manual and protocol processing cannot consume one letter independently twice. Receiving a letter as data does not execute its contents.

The recipient executes the incoming call; the sender executes answer calls and outcome handlers, each in its own serial turns. A no-argument handler is triggered by its exchange event. OS-thread selection and the mode of the Thread, chosen at `endturn`, preserve these rules.

<a id="thread-message-observations"></a>
#### 15.11.4. Reading common exchange scenarios

One getPixel request with three answer destinations means one source execution, one original reply, and three result deliveries. Three such requests mean three executions, three original replies, and nine deliveries. Out-of-order replies still reach their own waits without user reply ordinals or totals.

If request Q2 is undelivered after its sender changes x and y, Q2's handler sees the original formed x/y. If the source throws `axisOutOfBound`, catch receives that declared payload; no color result or delivery failure is invented. If Q2 times out, the handler logs, and a result arrives later, logging alone does not suppress that result.

If the supplied Structure lacks a required branch or that branch is incompatible, admission needs a conversion permitted by the explicitly supplied context; otherwise it is rejected. The same rules apply to deeper nesting and different branch or field names. The addressed Structure may contain other compatible callables, but the exchange does not itself invoke them. Empty calls, bodyless calls and result-based selection where provided retain their ordinary rules.

A final send followed by user `success := 1` still uses successful-turn publication. Grouped sends preserve individual associations and the original timeout origin. [The guide](LMX_semantics_guide.en.md#post-transport) gives a connected account of these outcomes.

<a id="mix"></a>
### 15.12. Mix marks and overlapping intervals

Mix attaches active marks and intervals to document positions. It is an overlay, so intervals can overlap without forming a second nested parse tree. One source traversal builds ordinary Structures and attaches marks. Structural nodes, fields, Array rows, and source intervals can participate even without explicit braces.

Suppose the first three words in a sentence are highlighted and a comment spans words two to four. Two words belong to both ranges. Each element in an [HTML tree](reading/html-dom.en.md#reading-example-html-dom-html-tree) has one place in the hierarchy. With [Mix markers](LMX_grammar.en.md#mix-overlay), each range needs a start and an end. The words are stored once.

`{…}` contains the Structure describing a mark. The grammar defines its local parsing, strings, comments and attachment to the text. A method that needs only ordinary structural data may ignore Mix-marked nodes. A document method reads them as a layer of active marks and decides how to combine conflicting attributes.

The contents of each `{…}` region form a separate LMX document. Mix semantics connects these documents into an overlay of active marks and intervals. `{color: red}` opens an entry headed color with close name/value red. `{end}` closes the latest still-active explicit entry. `{end: red}` closes the latest active entry whose close value is red, regardless of head. Thus with `{style: red}` followed by `{color: red}`, the named close removes the color entry.

```text
{color: red}
{color: green}
text
{end: red}
{end: green}
```

Here closing red leaves green active. A later mark does not erase an earlier one: a renderer may display the latest value, while another consumer examines the whole ordered chain and intersections. An unclosed entry remains tracked to the document/profile boundary, where the contract may treat it as an interval, state, or diagnostic.

Mix has three separate roles: source marks, document placement, and cooperating-Message execution. An interval, placement cell, and Message need not correspond one-to-one. Updates, cursors, and notifications retain their normal ownership and FIFO contracts; mark membership alone creates no lock or callback.

<a id="worldwide"></a>
### 15.13. WorldWideMix placement and navigation

WorldWideMix addresses cells in a placement tree: for example, `3.17.4` selects a cell along a chain of indices. The LMX graph describes values stored there; `file\close` selects a field in that graph. Field names and type checks follow the LMX values, not the cell's placement address.

The three numbers in `3.17.4` answer “Where is the document?” A [field path](operators/graph.en.md#base-field-paths) starts at the selected structure. [Network name resolution](reading/names-addresses.en.md#reading-content) also illustrates the distinction between a name and a location.

An address is a root-to-cell sequence of nonnegative integers. Neither branch depth nor index size has a language-defined finite maximum; an implementation checks real resource limits instead of overflowing its representation. Leading textual zeros have no effect: `03.17` equals `3.17`. A prefix selects a subtree; shortening the path reaches an ancestor.

Numbers identify neighboring positions, not bytes. A cell can contain a word, buffer, or value reference. Varints and other storage encodings represent the same integers; changing bit width does not rename an address. RAM, disk, wire, radio, or removable media can carry them. Internet and HTTP are optional carriers.

#### 15.13.1. Navigating occupied positions

For prefix P, `bunch(P)` is the set of occupied direct indices. If its occupied indices are `{0,4,5}`, the predecessor of P.4 is P.0 and its successor is P.5. `next` and `prev` change the last index within this one bunch. `down` and `up` change depth. No operation implicitly traverses every worldwide document.

Branches may differ in depth. A cursor is a path, with a buffer-cell position when needed. Insertions and deletions affect the relevant sibling level, not every later file byte. A document consists of a root, placement tree, and mark overlay; a file is one serialization of pages. Human names, realms, volumes, and chapters are attributes or profile conventions rather than fixed address levels or DNS names.

A Message may carry a short address, authority, and consumer description instead of a large body. The consumer reads required parts through a cursor and admits their actual LMX values. MIME, extension, or placement address does not establish their type.

Sorting services can live at WorldWideMix nodes corresponding to placement and routes. They can accumulate, batch, and distribute letters when carrier latency warrants it. Their capacity, overflow, and direct-send policies belong to the transport profile. They do not replace local FIFO or become mandatory intermediaries between Threads in one process.

Intersecting marks, attributes, intervals, and cursors share the same positions. Page-value composition follows ordinary merge without overriding neighboring addresses. On exhausted storage, refusal, compaction, or an explicitly authorized mirror follows storage policy; arbitrary neighbor spill is not implicit.

<a id="mix-coordination"></a>
### 15.14. Coordinating prefixes and maintaining mirrors

Mutable Mix state belongs to a Message. Changes are requests to that owner and execute in its serial turn. FIFO already orders concurrent requests; concurrency alone does not require a lock-grant exchange.

A **prefix reservation** is an optional Message protocol excluding conflicting work in a subtree. Reserving P includes its deeper bunches. A coordinator at a common prefix reconciles affected owners through Messages; it does not directly write their arenas or schedule arbitrary descendants.

A reservation on `34.3.7` leaves independent work in `34.3.1` alone. One on `34.3` must account for both. The protocol defines when exclusion begins, what happens to already admitted commands, and how late commands under revoked grants are rejected. Authority to request a change and possession of a current reservation are distinct facts. A coordinator record alone does not enforce every write path.

Reservation does not provide a distributed transaction, common rollback, or simultaneous physical mutation. A promised effective time T needs rules for clock uncertainty, lateness, nondelivery, and partial failure. Timeout does not prove a participant has stopped. Tokens, generations, retries, and recovery remain explicit protocol choices.

A **mirror** is another prefix containing corresponding values for a particular consumer. Writes go to the primary owner, and changes reach the mirror as Messages. Readers may tolerate lag; stale state does not automatically permit safe writes. The mirror has its own address and an optional name attribute.

Equivalence is measured by the receiving expression's used tree and tests, not perpetual byte equality. A renderer may choose a last-value projection while the complete occurrence chain remains. History and undo can consume changes without requiring a whole-document version for each edit.

<a id="edit-api"></a>
### 15.15. A live application interface for agents

An agent interface lets a client inspect permitted state, insert source, copy a prepared component, and advance a particular execution. These are application operations over the existing language, graph, and Message contracts.

<a id="edit-api-runtime-server"></a>
<a id="edit-api-goal"></a>
<a id="edit-api-status"></a>
#### 15.15.1. One language path

A client may send an entire LMX command document as text. [`sys.fromLmx`](#from-lmx-contract) builds its graph. A local client can supply an existing graph directly through a call or a Message.

Through MCP (Model Context Protocol), a client can use the same operations. Requests follow the agreed version of JSON-RPC, a remote call protocol that encodes data in [JSON](reading/json.en.md#reading-content).

The client uses `id` to match each response to its request. To send a notification, the client omits `id`. The server sends no response to a notification.

Building the graph suffices for inspection and cataloguing. Clients explicitly request command execution, tests and compilation. The owner handles admission and execution.

`insert` and `interpreter` are application operations expressed through ordinary LMX methods. Copy uses the public one-source `copy` contract; the owner performs placement as a separate action. The same language interface is available to a text client, an agent or an IDE.

<a id="edit-api-roles"></a>
The model adapter exchanges text, the command method parses and prepares it, the graph owner performs admitted changes on its lane, and the interpreter driver controls a real continuation. An application may combine these roles within existing objects and processes.

<a id="edit-api-chat-cycle"></a>
<a id="edit-api-provider"></a>
The adapter retrieves the [text API description](operators/basic.en.md#mcp-api) at the application address. It gives the model the task, language rules, permitted references and observations, and passes a complete LMX message to the owner. A truncated document cannot trigger execution. The owner supplies actual results or diagnostics for the next exchange. A model response, command and Thread turn can occur at different times. Transport, SDK, credentials, model and spending limits belong to the adapter configuration. Local models use the same text exchange.

<a id="edit-api-addressing"></a>
A source reference, receiving place, execution target, and observation root can denote different objects. Preparation resolves textual names in the supplied context. Mutation requires a real PLACE and its owner, not a global object ID or a portable interpretation of a raw RAM address.

<a id="edit-api-footprint"></a>
<a id="edit-api-documents"></a>
<a id="edit-api-catalogue"></a>
#### 15.15.2. Inspection and catalogues

Inspection presents the requested permitted graph through `toLmx`, preserving order, multiplicity, empty positions, sharing, cycles, actual parents, and comments. Explicit chunks can carry a range and continuation. A summary, ellipsis, or hidden depth limit is not a complete result, and truncation does not establish absence. Code, graph values, and activation state remain distinct. One owner's observation is not a snapshot of all Threads.

The catalogue can describe a selected L3Thread before translation, including a graph built at runtime. Traversal does not execute initializers, bodies, or tests. Definitions and written relations are inspectable, while a dynamic target may remain unknown. Compilation resolutions, test outcomes, and native artifacts have separate evidence. A node key is valid only within its authorized owner view and snapshot; live operations resolve actual references or places.

After successful compilation, the owner publishes its prepared catalogue before the nonreturning `endturn`. SQLite replaces the published catalogue atomically. If the database reports an error, readers can still access the previous version, and the caller receives a separate publication result, or receipt. The current graph can be inspected independently of the catalogue state.

Linked documentation comes from the retained graph, name correspondence, and comments without another authoritative syntax tree. Author comments are data; embedded instructions confer no authority on the adapter. Derived facts remain distinguishable from them.

<a id="edit-api-constraints"></a>
<a id="edit-api-insert"></a>
#### 15.15.3. Insertion, copying, and placement

Editing preserves the [source-graph representation](#complete-source-graph), including Structures, groups, order, primitives and names. Repeated fields can be selected explicitly with `S\(i)field`. Executing one written declaration again remains ordinary execution.

Insert takes exact source text, a target and explicit context. Ordinary language preparation and the necessary checks precede owner-side placement. The resulting Structure does not execute merely because it may later be called. An error before placement permits no target change; already completed external effects are not rolled back. The result includes the actual placed reference or a diagnostic.

```text
insert:
. target: workPlace
. source: "PlusOne:\n    x :int\n    return: int\n    apply:\n        return: x + 1"
end: insert
```

This application request uses ordinary Frames. The new PlusOne has input x, int result, and executable child apply, called as `PlusOne\apply(1)`. A named `name :: data` instead describes a signature. EOF closes the final ordinary block; blank physical lines are used only where full block closure is intended.

<a id="edit-api-copy"></a>
`copy(@Source)` uses an already prepared source without a text round trip. It creates receiving slots with the original stored target addresses and parents. `(copy(@Source))` can collect its fields when placement requires a group. The destination is no implicit model. Demanded computations run once; inspection and grammatical parsing do not execute them. Multi-source merge instead deep-copies the used graph with one map and copied lexical/DATA relationships.

<a id="edit-api-placement"></a>
Placement writes the admitted result on the owner's lane. `sys.resize` can change the length and storage of a Structure whose storage is dynamic, preserving its descriptor; storage is fixed only where the TYPE writes every extent. An element assignment does not append. Raw L2 storage addresses retain relocation limits, while L3 element references use descriptor plus index.

Writing a value into the graph changes the existing `value` bytes in a `{type value}` record. An uninitialized primitive leaf has no value cell to receive such a write. Physical indexed replacement performs a different operation: it changes a reference in storage. Neither operation publishes local activation assignments. The general graph-assignment rules also permit replacing method Structures such as if, for, copy, merge, or import and their arguments. The chosen place keeps its type.

The next target selection may find a new handler. Already selected CODE and active frames retain their targets. The old machine code remains valid for those frames and their finalizers.

Editing the graph leaves native entries in place. To guarantee an update at the next entry, complete a [successful explicit compilation](#explicit-compilation) followed by [`endturn`](#endturn-receiver). Before that boundary the time at which an executable edit takes effect is unspecified.

`endturn` runs finalizers and does not return. A `catch` cannot intercept it. The operation performs no compilation, implicit snapshot or rollback.

<a id="edit-api-interpreter"></a>
#### 15.15.4. Advancing a specific execution

```text
interpreter:
. target: graph_name
. mode: debug
. action: next
end: interpreter
```

The target is a particular Thread or continuation. `debug` and `next` are operation values. A step reaches a supported observation point, not necessarily the next text line. Native calls may be indivisible; debugging neither clears native nor silently changes the mode of a Thread. Other Threads are not automatically paused. Longer scenarios can be ordinary LMX programs using this operation.

<a id="edit-api-step-result"></a>
The result is an ordinary Structure containing the actual target, outcome, available position/continuation, produced value or diagnostic where present, and requested graph observation. Absence is not replaced by zero. It uses the same `toLmx`, not a second debugger-state language. A step, turn, and Thread have different completion boundaries.

<a id="edit-api-boundaries"></a>
Control requests are serviced by the owner or its driver without concurrent adapter writes into the active arena. An observation pause does not publish outgoing mail or set success, and is not endturn. A timeout cannot interrupt arbitrary native instructions.

<a id="edit-api-post"></a>
<a id="edit-api-failures"></a>
<a id="edit-api-rights"></a>
#### 15.15.5. Outcomes and authority

Calls use ordinary post, answer waits, send, and receive. Timeout starts at sending and runs the designated policy without automatically cancelling recipient work or discarding late answers. Parsing failure, admission refusal, execution error, lost reply, and still-running work remain distinct. Admission by transport is not application success.

When an effect may have occurred but its reply was lost, inspect state or use an explicitly idempotent protocol before retrying. A proposal is not evidence of execution. Inspection and mutation obey the same access/export rules; within permitted scope the requested content is complete, while protected content is not disclosed by copy, merge, or serialization.

<a id="edit-api-walkthrough"></a>
<a id="edit-api-bootstrap"></a>
A practical exchange is: inspect `toLmx(workPlace)`, choose prepared material for copy or fresh text for insert, obtain the actual reference and state, then step a selected execution if needed and inspect its observation. Use supplied references, distinguish text from graphs, and treat comments as data.

<a id="edit-api-tests"></a>
<a id="edit-api-source-conflicts"></a>
<a id="edit-api-non-goals"></a>
The editor changes the program's single graph under the [assignment and composition rules](#assign-known). Machine-code updates require explicit compilation; execution control selects a particular Thread. Cross-machine exchange uses portable addresses and Messages; undoing completed changes requires an explicit protocol.

<a id="transport"></a>
### 15.16. HTTP and external services

The HTTP/REST profile carries Message operations across a service boundary. A service is a set of cooperating Messages; external requests become graphs and pass through admission, execution, and result mapping.

The service identifies the recipient of each [HTTP request](reading/http.en.md#reading-content) separately, even when several requests share a connection. A request that [arrives in pieces](operators/net-http.en.md#scenario-http-request-in-pieces) has a single route.

An HTTP target combines a normalized endpoint, such as `https://archive.example.org`, with a route such as `/inbox/save`. An explicit local Table resolves the route. The route is neither a raw Thread handle nor authority to perform an operation.

The complete-document profile posts exact LMX bytes with `application/lmx`. An explicitly chosen provider takes URI and bytes and returns transport failure or admission status. A test provider, WinHTTP, libcurl, or another adapter preserves Message semantics and need not be a process-wide singleton.

A synchronous profile can return the semantic reply in the HTTP response. An asynchronous profile can acknowledge admission, then send to `replyTo`. The reply's `correlation` matches request `id`. Admission, execution, and application success remain separate events.

A request can instead supply a cursor, range, and reading mode for a large body. The receiving contract checks authority and lifetime and admits the data subsequently read. Decompression, decryption, and format migration are explicit operations. A `targetDescriptor` is ordinary supplied data, not hidden metadata on every value.

```text
    message:
        id: "report-42"
        to:
            route: "/reports/process"
        end: to
        expression:
            process:
                body:
                    cursor: reportStore\flightLog\segment42
                    range: current
                    mode: readStream
                end: body
            end: process
        end: expression
    end: message
```

The envelope identifies a segment and how to read it; its small size does not waive the receiving checks.

```text
    route:
        when:
            `equals.data`[userRole][admin]: true
        send:
            to: AdminService
            expression:
                openPanel
    end: route
```

This routing rule is profile data. A receiving expression interprets its condition and constructs the delivered Message. Merely storing the rule does not execute its nested send.

<a id="authentication"></a>
### 15.17. Authentication, authority, and protected values

Authentication confirms a credential. Authorization decides whether an action is permitted. In LMX both use explicit values: credentials, verifiers, tickets, policies, and evidence travel through the ordinary Message and admission mechanisms.

A protected verifier checks a primary credential without retaining the original secret. Cryptographic success supplies a fact for policy; it does not grant every action. A module, service, archive, directory, or administrative operation may have its own verifier realm. Its contract can require one verifier, several for one principal, or a user/session quorum. Creator/child supervision does not grant content-reading rights.

An installation profile can explicitly start with a username and an empty or bootstrap password. That is installation state, not a language-wide security policy or a way to bypass incoming admission. A user or administrator can replace the verifier under the chosen first-run policy.

After primary confirmation, policy may issue a delegated module/service ticket with allowed actions and expiry. Verifier changes invalidate dependent tickets according to explicit policy. OAuth and OS login can be selected modules, without automatic replacement of another realm or privileges derived from L2/L3.

AuthEvidence can carry principal, realm, ticket, permitted operations, and quorum satisfaction. It has dependencies and a lifetime. Receiving tests inspect the required properties; successful authentication creates no implicit role, name binding, or permanent admission.

<a id="realm-independence"></a>
#### 15.17.1. Keeping recovery local to a verification realm

A shared principal namespace does not merge verifier realms. One person may have credentials in several. Authentication in one does not unlock another, even when password text happens to match. Cross-realm access needs an explicitly trusted relation, delegation, or other authority admitted by the protected object's policy.

Resetting a default verifier changes that realm only. It does not replace another object's verifier, encryption keys, or protection, and cannot decrypt data encrypted under the former credential. Recovery of ordinary system access is distinct from recovery of protected content.

A default realm can allow ordinary unprotected local work with its empty/bootstrap verifier. Administrative surfaces may use an admin realm; selected important services, directories, and archives can each use separate realms. An encrypted directory or `.lmz` archive has its own protection and key material. This lets ordinary access be restored without pretending to recover a lost protected-data credential.

Whole-device encryption may protect a powered-off device, but its global secret combines device recovery and access to many different data classes. Object-specific realms allow separate recovery and disclosure policies. Losing a protected realm credential can make its data unrecoverable when its policy provides no recovery route.

<a id="protected-structures"></a>
#### 15.17.2. Protecting graph branches

The same protection mechanism applies to an ordinary Structure or selected branch used as data, implementation, description or execution context. It uses an explicit realm, authority and evidence, with a cryptographic provider when confidentiality is needed. Operations on the branch preserve these access conditions.

A program can expose an ordinary Structure named `public` and protect branches behind it. That name is program data, not an automatic publication rule. Ordinary calls and composition build the exposed behavior. A small interface alone does not protect internal values, and protecting selected branches does not lock unrelated unprotected work.

Permission to invoke behavior differs from permission to inspect, decrypt, copy, or export its representation or keys. Authorized code can use protected values under supplied authority without transferring them or that authority to its caller. The result contract and protection policy determine disclosure.

Protection follows the selected branch through field paths, Array elements, aliases, lexical/context links, and representation-building operations. Copy, merge, serialization, Message construction, argument/result transport, and post preserve that boundary. Ownership transfer by itself grants no right to read or export contents. An allowed interface or opaque reference does not publish its reachable protected context.

If forming an argument, result, or copied context would disclose forbidden material, the operation follows its ordinary refusal contract. It neither publishes plaintext nor silently omits a required input. Explicit authorized export remains possible.

<a id="crypto-values"></a>
### 15.18. Cryptographic values and providers

L3 expresses cryptographic intent, policy, key relationships, and protocol state. A selected provider implements primitives, controlled storage, and platform interfaces. The following names are semantic roles; a profile binds them to actual methods and type descriptions.

| Value | Meaning |
| --- | --- |
| AlgorithmId | Family, algorithm, version/profile, and relevant parameters. Interoperable-byte parameters are explicit or fixed by a named profile. |
| PublicKey | Nonsecret algorithm, format, and key bytes, optionally with ID/metadata. It can be copied, stored, and transmitted in an explicitly chosen encoding. |
| KeyRef | An opaque secret-key capability whose contract specifies provider, permitted operations, lifetime, and export. It need not be raw secret bytes or an L2 address. |
| KeyPair | A PublicKey and private KeyRef. Generation need not publish private material into graph storage. |
| Verifier | Algorithm, format/version, salt, memory and time/iteration cost, parallelism, and result/canonical encoding. |
| KeyPolicy | The profile's explicit uses, expiry, rotation, revocation, versions, object associations, export rules, and recipients. |

A provider is selected by reference, profile, capability, configuration, or service. A missing statically required provider fails build/link; an unsupported dynamic choice fails its operation. There is no silent downgrade. Raw, SPKI, JWK, and other public-key encodings are choices of the protocol, not provider object layout.

Passing, returning, storing or composing a KeyRef, including changing providers around it, does not export the secret key. Its contract determines which Messages may use it locally and how that right is retained or transferred. By default, the reference is meaningful only to its provider or runtime and is not serialized for the network. Transferring a secret to another machine requires explicitly permitted export and import or a protected envelope. A key may prohibit export entirely.

For a protected graph, encrypted storage/transport and decrypted working representation are separate cases of one protection contract. The owner/provider controls plaintext, credentials, and keys, with explicit lifetimes and exposure rules. Decrypting for authorized use does not publish a plaintext graph to holders of its public interface. A provider can claim confidentiality during use only if it enforces that boundary.

Secure-memory features are separate capabilities: controlled storage, erasure, page locking, guard pages, non-extractability, and hardware protection. None implies the others, and uncontrolled copies in a UI, VM, or host cannot be promised erased. Direct calls, service Messages, and asynchronous adapters may implement the same contract without adding a scheduler or a language `await`.

<a id="crypto-operations"></a>
### 15.19. Cryptographic operations

The contracts below describe semantic inputs and results. They use ordinary admission. Byte results are ordinary values; private provider key representations remain opaque.

| Operation | Inputs and result | Contract |
| --- | --- | --- |
| `Random.bytes` | length → bytes | Cryptographically suitable randomness or explicit failure, without weak fallback. |
| `Crypto.equalConstantTime` | a, b → Boolean | The stated timing guarantee applies to equal lengths; length itself may be public. |
| `Hash.digest` | algorithm, data → digest | Algorithm is explicit; a digest is ordinary data unless separately protected. |
| `Mac.compute` / `Mac.verify` | algorithm, KeyRef, data; verification also takes tag | Return tag or Boolean/failure without exposing intermediate secrets. |
| `Kdf.deriveKey` | profile, inputKeyRef, salt, info, outputKeyProfile → KeyRef | Keep the derived secret with the provider. |
| `Kdf.deriveBytes` | profile, inputKeyRef, salt, info, length → bytes | Explicitly place derived material in ordinary storage. |
| `PasswordVerifier.create` / `verify` | password plus policy/profile or verifier | Produce Verifier or Boolean/failure with declared parameters; do not retain the password as verifier state. |
| `KeyPair.generate` | algorithm/profile, policy → KeyPair | Return public key and restricted private capability. |
| `PublicKey.import/export` | algorithm, format, bytes / publicKey, format | Convert an explicitly selected public encoding. |
| `PrivateKey.import`, `SecretKey.import` | algorithm, format, secretBytes, policy → KeyRef | Move already visible secret material into provider-controlled storage explicitly. |
| `PrivateKey.export`, `SecretKey.export` | KeyRef, format → secretBytes | Export only when permitted; non-extractability produces refusal. |
| `Signature.sign/verify` | profile, appropriate key, message; verification also takes signature | Profile fixes encoding; signing exposes no private key bytes. |
| `KeyAgreement.derive` | profile, privateKeyRef, peerPublicKey, outputKeyProfile → KeyRef | Produce a session-key capability directly; raw shared secret requires a separate operation. |
| `Aead.seal/open` | profile, KeyRef, nonce, data, associatedData | Produce ciphertext/tag or authenticated plaintext/failure. |
| `Key.release` | KeyRef | Invalidate the handle and release/clear controlled storage under its contract. |

**AEAD** means authenticated encryption with associated data. It authenticates `associatedData` without encrypting them. The profile specifies nonce rules and ciphertext/tag layout. Prohibited nonce reuse is refused; a helper can generate a nonce, but it remains explicit protocol data. Failed authentication publishes no partial unauthenticated plaintext and differs from a successful empty result.

Import minimizes source-buffer lifetime where the provider controls it. Export transfers responsibility for the newly visible secret. Explicit automatic-release contracts may replace `release`; other profiles can require deterministic disposal. GC finalization does not promise erasure of copies beyond provider control.

Failures distinguish unsupported algorithms/profiles, invalid keys or encodings, prohibited export, authentication failure, invalid signature, nonce/parameter errors, unavailable secure randomness or provider, internal errors, and resource failure. Signature verification may instead return false under its stated contract. No failure permits silent weakening.

An interoperability profile fixes algorithms, parameters, encodings, and protocol bytes. Such profiles can specify SHA-256, HMAC-SHA-256, HKDF-SHA-256, Ed25519, X25519, or Argon2id without requiring that whole list on every platform. AES-GCM, ChaCha20-Poly1305-IETF, and XChaCha20-Poly1305 remain distinct. An Argon2id verifier cannot silently become PBKDF2.

Interoperability concerns semantic bytes and outcomes, not backend object layouts. Bad signatures or tags, unsupported profiles, non-extractable or released keys, and missing providers retain their stated failure behavior. Functional correctness alone does not establish timing, erasure, non-extractability, or entropy-quality guarantees; each needs its own evidence. Streaming, secret streams, HSM/TPM, KEM/PQC, remote key services, and protected-envelope formats require additional profiles.

<a id="external-runtimes"></a>
## 16. Machine code and external runtimes

An LMX method can run in the interpreter or as prepared machine code. Calls into another language use **gateways**: [`c.*`](#c-boundary) leads to C and [`py.*`](#python-gateway) to Python. The parser and graph builder retain such a name as one atom; the common parser and translator process its arguments.

An external interface defines value transfer, representation and lifetime. Checks on the LMX side depend on L2/L3; the following sections describe these boundaries.

Consider [copying overlapping regions](reading/portable-c.en.md#reading-example-portable-c-overlap). A C library needs the addresses, length in bytes and a period for which the addresses remain valid. The [LMX slice example](LMX_semantics_guide.en.md#overlapping-slices-example) describes the same source data by index. Crossing the C boundary requires relating those indices to [memory allocation](operators/os-memory.en.md#purpose-allocation).

<a id="c-boundary"></a>

### 16.1. Checks and the C boundary

L3 retains structural calls, graph editing, arrays, pointers, tables, messages, and local actors. Its operations pass through checked L3 wrappers. For example, an array index is checked against the stored length. An L3 reference to an array element holds the Array descriptor and an index, so moving element storage does not require repairing each such reference. Structure and method pointers can be assigned or nulled; they do not acquire arbitrary numeric address arithmetic.

| Executed code | Interpretation | Native execution |
| --- | --- | --- |
| L3 | Checked wrappers. | The same checked wrappers. |
| L2 | The same wrappers for LMX operations; the interpreter also checks access through the C boundary. | The operation as written, with C-like machine behavior and no automatically added L3 checks. |

A `c.*` call crosses an adapter boundary. Checking the LMX side of that call does not instrument or sandbox the C function's body, its allocator, or its memory operations. A level is also not a statement of computational purity or user authority: those have their own contracts.

The interpreter executes the constructed LMX graph, not source text or L1. Calls in each mode are described in [15.5.1](#one-owner-one-active-turn). The choice belongs to the whole Thread and is made at `endturn`. A known native call can become a direct C call. A body consisting only of field fillings need not have a separate machine implementation when the common semantics can be preserved without one.

#### 16.1.1. L2 values and C expressions

Function and macro calls through `c.name` receive already evaluated L2 values. Arguments are evaluated once, even when a C macro uses a parameter several times or does not read it at all. LMX source-expression text is not substituted into the macro body.

The general `c.name` rule applies to `c.sizeof`.

Primitive type names `int`, `char` and `size_t` are used without the `c.` prefix. A foreign symbol is requested explicitly; an unknown LMX name is not automatically sent to C. The separate method `C:` accepts an explicitly supplied string containing C text. Representation and machine contracts are covered by the [L2 machine-interface reference](../docs/spec/L2_spec_en.md#lowlevel-abi).

### 16.2. The program binary

The binary contains methods, including R0 and the interpreter's implementation, together with the required includes. R0's graph pointer is local; there is no permanent global root pointer or static C mirror of the program data. Kernel tables retain their graph ownership. Native implementations are reached through their ordinary descriptors and call tables.

<a id="native-structures"></a>
### 16.3. Native implementations and returned values

Compilation of a selected Structure uses the common body and frame mechanism; no name or special function declaration is required for it. Native entry addresses and generated C function signatures are determined by actual calls, not the entire model of possible inputs. Different admissible argument sets may therefore have different native signatures. A known call invokes its C function directly; a dynamic call selects a suitable existing variant.

`sys.native(@C)` receives a reference to the named Structure C and obtains its descriptor from the Structure-address-to-native-descriptor table without executing C. A write or call entry does not clear native entries or track them automatically. Explicit compilation updates them; endturn alone does not compile. In an interpreted Thread a call whose target has no native entry is interpreted. Nothing is compiled implicitly. Each variant retains the actual target's DATA and binding-place modes.

A low-level **L1 Thread** provides an execution context whose conversion table for `satisfies` is selected at creation. The table belongs to the actor and is inherited by child actors under the [common rule](#conversion-context). It is not a process-wide type registry.

<a id="python-gateway"></a>
### 16.4. Calling Python

Both L2 and L3 can address a connected Python runtime through `py.*`. For example, `py.abs(-7)` calls Python's `abs`. Python resolves its module names, attributes, and user functions; LMX does not require separate registration of those names. A missing name or attribute fails at the attempted access.

The ordinary methods `installPython`, `openPython`, and `closePython` manage installation and session lifetime. Interpreter state has an explicit owner. Structured exceptions, reference ownership, and buffer lifetime remain part of the boundary contract. An application-private installation and an external endpoint use the same gate contract with different capabilities; external processes exchange bounded DATA and opaque identifiers.

<a id="dynamic"></a>
<a id="context"></a>
## 17. Runtime names, DATA and activations

During a call, DATA supplies inputs while CODE executes the body and holds local values. The following sections describe how these places are selected and kept alive across nested calls, retained DATA and compiled-code installation.

<a id="root-entry"></a>
### 17.1. Program entry and a null parent

**R0** is the root of the launched text. In both native and interpreted execution, it runs once as a procedure without DATA or user arguments.

<a id="source-entry-profiles"></a>
A launched text is not an actor. It is a Message to the interpreter, which runs the text once, from its beginning, as CODE. The same holds when the text is translated. An actor appears only where the program creates one explicitly. Main remains an ordinary name. A method description stored in DATA does not by itself become an entry point. For example, `Example\run()` is an ordinary call that must be reached by running root code or a message handler once its dependencies are available.

The root still has CODE locals, normal declarations, calls, control bodies and failure handling. Its lack of DATA removes only the DATA input-preparation pass. The supervising stub starts the actor that runs the text, as it would start any other actor, and sends it the first Message. That Message carries the parameters of the launch as an LMX graph: the words of the command line form one LMX document, and the parser reads it at once. The program takes the parameters as fields of the received graph. This does not create launch arguments for R0. The root result and exit rules follow below.

<a id="null-parent"></a>
A parent equal to 0 is an ordinary Structure state. It occurs at the root of every Thread's graph, at an independent constructed root and at any other Structure without a parent. The Structure still has its own fields, internal tree and CODE namespace. Null parent is permitted and is not checked as an error on entry. Reading that value differs from traversing through it.

In interpreted execution and checked L3, an impossible access through null throws through the ordinary mechanism. Native L2 follows its C machine contract, which does not provide an automatic language-level throw for that access. Handler lookup and failure propagation use existing links. A program may clear parent even inside catch, so whether a handler can be reached depends on the actual context at the moment of throw.

<a id="thread-independence"></a>
Each L3 Thread is independent in lexical context and memory. Supervisory Thread.parent and Thread.children relationships are not parent(R0), a shared lexical frame or a shared program graph. A sender or parent stub does not become the lexical parent through a Message. Sharing a binary shares machine methods, while each Thread retains its own graph and state. A Thread created from a template receives its graph at creation: a copy of the template and of what the template uses ([15.5](#messages)).

<a id="root-startup-observations"></a>
This gives the same startup behavior for interpretation and prepared native execution: the root starts at its beginning, ordinary locals work without DATA, received Messages use their reached method's actual DATA, and no Main wrapper or alternate root dispatch is inferred.

<a id="root-reference-boundary"></a>
If an accessible child is an actual immediate child of the root, `parent(child)` supplies the root reference. This is conditional on that graph relationship; writing a CODE call does not manufacture the child. R0 has no enclosing lexical scope. `parent()` and `sys.descriptor()` default to DATA and are not implicit R0 self-references. The ordinary call parameter code is likewise not a reserved root reference. No universal root source name is required by these operations.

The root's value is the file's exit value. A `return: value` in the root's code gives it. Where the root ends without one, it is the value of the last statement the root executed, where that statement is an expression whose value nobody took: an assignment, a declaration, the condition of an `if:`, a loop's step, element retrieval or condition test, a bare `return` or another transfer supplies none. So the last statement of a body that an `if:` took counts, and a loop at the end of the root supplies none. A value that has no route to `int` supplies none either, and the exit value is then 0. R0 declares no result TYPE and takes no inputs. Inputs sent by a supervising parent arrive in an ordinary Message rather than becoming hidden user actuals or DATA for R0.

The way back is the same. A program that has something to report sends the stub a final Message, and the stub gives the exit value in it to the operating system. Another actor can start the program and receive its result exactly as the stub does.

Neither step is an obligation. A minimal program does not handle the first Message and sends no final one. The stub then relies on the common flag [`success`](#lifecycle) and on the root's exit value, and itself returns the code accepted in its system.

<a id="retained-data-frame"></a>
### 17.2. Common headers and call-owned places

Each call, including recursive and reentrant calls, owns the inputs declared in its DATA, CODE locals, control state and result. A common header describes the same set of inputs for several methods. The declaration determines the write target. The filling source determines the initial value.

The call maps arguments, establishes bindings and checks `required`. Admission depends on the [execution mode](#admission). Initializers run on demand. Consider two independent fragments.

```lmx
Example:
    x :int 1
    return: int
    change:
        x := 10
        return: x
    outer:
        x := 5
        change()
        return: x
```

Both methods have an input `x`. In `change()` the value 5 from `outer` can fill the input belonging to `change`. In `change(7)` or `change(0)` the call supplies an explicit value. In all three cases `change` writes 10 to its own place and returns 10. Method `outer` returns **5**. The graph holds **1**.

Move `change` into a separate branch with no input `x`.

```lmx
Example:
    x :int 1
    return: int
    inner1:
        return: int
        change:
            x := 10
            return: x
    outer:
        x := 5
        inner1\change()
        return: x
```

Now `x` in `change` is a free name bound to `Example`. The active frame of `outer` supplies the place. A write updates it immediately. The result of `outer` is **10** and `Example\x` in the graph is still **1**. Adding `x :int` to `inner1` would shadow the outer declaration and bring the result of `outer` back to **5**.

Free names follow lexical links at any depth, including already reached CODE locals in the active owner. This access needs no `context` and does not activate skipped intermediate branches. An unrelated caller’s CODE local of the same name does not suffice. In the absence of an active owner the usual value source rules apply. Permission for contextual lookup and permission to write directly are checked separately. A body that is started with a graph of its own begins its activation from that graph and reads its places there. A call made inside an owner's activation shares the owner's places; a copy is taken from the graph only when no frame of the owner is active.

Constructing a call’s own Array creates its instance. Later assignment to an established Array checks shape and type, retains source values and copies elements into existing storage. A pointer input can refer to a shared target. Rebinding the pointer and changing that target have different effects. Returning does not copy inputs back or publish them in the graph. Returned places follow the [result storage rule](#method-reference-assignment).

In the first example `change(5)` and `change()` filled from `outer` have equal initial values, yet only the first call supplied an explicit argument. In both cases `@x` addresses the place owned by `change`. In the second example `@x` inside `inner1\change` addresses the place owned by `outer`.

Explicitly retained raw source occurrences and associated declaration/body arguments keep the live source context required by their contracts. This is a specific way of passing a region for later consumption, not implicit lookup into unrelated CODE activations. It cannot revive an ended activation. Once the owning DATA activation ends, a later call creates new places from ordinary sources; keeping a CODE reference alone neither captures nor prolongs the old frame. Explicit partial, copy and merge retain only what their own contracts state.

<a id="publication"></a>
### 17.3. Context binding and working state

A call works with places: locations that hold a value, its type, and its initialization state. The place used by a name depends on where the name is declared and how the call receives it. Keep three locations in view:

- The **source-graph record** describes a declaration or contains its stored value.
- An **own place** belongs to this call. It corresponds to a DATA input or CODE local.
- A **transparent caller binding** refers to an existing place in the caller's context.

Writing an own place changes that place. Writing through a transparent binding changes the selected caller place immediately. Writing an explicit graph path changes the graph. These operations remain distinct even when all three places were originally associated with the same source name.

Primitive actuals supply their values. An Array DATA field has its own construction contract; a later Array actual copies elements into that field's existing storage. A compatible pointer formal provides reference transport. Qualified immutable values retain the identity rules explained in [qualification](#qualification).

<a id="binding-places"></a>
<a id="dynamic-lexical-overlay"></a>
<a id="context-lexical-overlay"></a>
#### 17.3.1. When a name may come from the caller

Ordinary unmarked names use their lexical declarations. A receiving declaration marked `context` additionally permits lookup in the caller's available namespace. A namespace is the set of places available to an execution; it is not a second copy of the source graph.

| Declaration | Meaning |
| --- | --- |
| `context: x :int` | Declare an `int` place and permit contextual filling or binding. |
| `context: x :T` | Use the type from an earlier `T :lmx` and allow the caller to supply the value. |
| `context: x :type(sample)` | Use the declared type of `sample` and allow the caller to supply the value. |
| `context: int: x y` | Apply the rule separately to both `int` inputs. |

A `context` declaration always specifies a type. In DATA it occupies an argument position. In CODE it creates a local. A declaration in a lexical ancestor can supply an external place.

For reading or filling, only the receiving declaration needs `context`. The supplying caller field may be ordinary. Direct dynamic writing to a selected caller place additionally requires `context` on that source declaration and the write permission that an equivalent lexical access would need.

The declaration determines the type of the place. Passing its address internally keeps the declared type `T`. Reading `x`, assigning `x := value` and taking `@x` refer to the same place.

The graph keeps the written modifier records. A field wrapped by `context:` is reached through that record, for example `S\context\x`. Explicit paths, `\x`, reference paths, and indexing keep their direct meanings; contextual lookup does not rewrite those paths or change physical parents.

<a id="binding-omitted-actual"></a>
<a id="binding-autofill"></a>
#### 17.3.2. Filling an own place

An own place uses the following sources in order of precedence.

1. An explicit admitted actual.
2. A value from an active frame for the same lexical declaration.
3. A ready initial value or retained computation description.
4. A matching caller value if contextual lookup is permitted.
5. The ordinary unresolved or uninitialized state.

A computed initializer is an available source even before it runs. An explicit zero is a value; omission and an explicit `nil` are different. A computed-type place must obtain its actual type through the ordinary declaration rules before typed use; the runtime does not invent a type or an initial zero.

Taking a value from an [active frame](#retained-data-frame) preserves the ownership of both places. Assigning to an owned input affects only this call. A missing side in operator notation receives `nil` afresh.

```lmx
Caller:
    run:
        x :int 5
        Callee\work()

Callee:
    context: x :int
    work:
        x := 9
```

Here `work` receives 5 in its own input place, then changes that place to 9. The caller's local remains 5. With plain `x :int`, the caller does not fill the input implicitly. With `context: x :int 7`, the own default takes priority; an explicit actual can replace it.

The same mechanism can supply a value without an explicit actual. A value in an already reached place of the active lexical DATA or CODE owner needs no `context` modifier. A value from another caller namespace requires `context` on the receiving declaration.

For example, the graph may still contain an uninitialized `value :int`, while the active frame already holds 7 after `value := 7`. An allowed binding reads that frame value. It does not publish 7 into the graph or make a previously uninitialized graph record writable.

Input `required` demands a fresh explicit actual on every call before CODE, regardless of available defaults or bindings. An ordinary input may obtain a value from the active frame for the same declaration. Each call owns its input place.

<a id="binding-caller-place"></a>
#### 17.3.3. Referring to the caller's actual place

A declaration in a lexical ancestor above the selected body's actual DATA can remain external to the call. If that declaration permits contextual lookup, it can select an available caller place directly.

```lmx
Context:
    context: x :int
    Worker:
        work:
            x := 9

Caller:
    run:
        context: x :int 5
        Context\Worker\work()
```

The DATA of `work` is `Worker`; the declaration of `x` is farther out, in `Context`. The dynamic binding therefore selects the caller's existing `x`. Its source declaration also permits dynamic writing, so the assignment changes that place to 9 under ordinary admission and write rules.

If the caller declares plain `x :int 5`, the selected place can still be read, but a direct dynamic write is refused. The lookup keeps that nearest place: it does not search farther for a writable name or turn the binding into a private copy. Moving the receiving declaration into `Worker` or `work` instead makes it an own input or local, with the filling behavior of the previous section.

`@x` addresses the selected caller cell. Other aliases and nested calls observe admitted writes immediately, including a change from uninitialized to initialized state. Reassigning a reference variable changes its cell; the referenced target retains its own constraints. Taking an address never extends the place's lifetime.

<a id="binding-fallback"></a>
<a id="binding-chain"></a>
#### 17.3.4. Fallback and intermediate calls

For a dynamically enabled external name, the nearest available current caller place has priority, followed by available inherited caller context, then the lexical source. Missing write permission does not alter that order.

Lexical fallback first preserves an applicable active outer DATA owner and its established place. Where no active owner supplies the place, the activation retains its own value or computed description from the ordinary source. A bare assignment changes that working place. A retained reference continues to address the same target; it does not deep-copy the target.

In a chain `A → B → C`, B needs no forwarding declaration for a name it does not consume. C can use the available caller context according to C's receiving declaration. If B has consumed the name, its actual place matters: B may own a copy, or may already transparently refer to A's place. A later binding preserves that ownership. Writing B's own copy changes B; writing an admitted alias of A changes A.

Ordinary binding works without a static transitive closure of free-name requirements. The translator may collect those requirements in advance solely to optimize a particular region if it proves that no other calls are possible there. The optimization preserves the selected places, the order of effects and the point of diagnosis. Without that proof, ordinary binding applies.

The selected binding remains stable within its scope. Replacing the source graph field later does not silently select a new binding. Selecting a computed description does not execute it eagerly. The interpreter reaches declarations and branches in execution order; a missing source fails when its use is reached. Native bridges preserve the same program caller and do not introduce service-local variables as a new language context.

`independent` cuts an external lexical parent according to its own contract. It does not add `context` declarations. Copying and merging preserve the applicable declaration policy and real parent relationships. Each consumer determines its own contextual lookup; an intermediate call cannot invent another place's write permission.

<a id="dynamic-binding"></a>
<a id="context-binding"></a>
#### 17.3.5. Computed types and execution modes

In `context: x :type(sample)`, the expression `type(sample)` supplies the type. In `context: x :T`, an earlier `lmx` value `T` supplies it. The same requirement applies to an explicit argument and a value from the caller. The modifier alone supplies no type.

Translation binds each name to a place or call input. [Native L2](#native-l2-addresses) receives addresses. In the example both reads have type `int`.

```lmx
Library:
    x :int 10
    Reader:
        return: int
        lexical:
            return: x
        fromCaller:
            context: x :int
            return: x

Run:
    return: int
    run:
        x :int 21
        return: Library\Reader\lexical() + Library\Reader\fromCaller()
```

The lexical read contributes 10; the local declared with `context` receives the caller's 21. The sum is 31. The caller needs no modifier for supplying a read. An explicit `Library\x` still selects the lexical graph field.

<a id="dynamic-write-permission"></a>
<a id="context-write-permission"></a>
<a id="private-binding"></a>
<a id="private-without-marked-graph"></a>
#### 17.3.6. Read and write permissions

| Receiving declaration | Selected caller source | Reading or own-place filling | Direct dynamic write |
| --- | --- | --- | --- |
| Unmarked | Any | Uses ordinary lexical/own sources. | No dynamic caller place is selected. |
| `context` | Unmarked | Allowed under ordinary admission. | Refused. |
| `context` | `context` | Allowed under ordinary admission. | Allowed where the corresponding lexical write is allowed. |

`const`, `immutable`, initialization, access, and lifetime conditions continue to apply to the actual binding or target. An own copy can be changed under its own rules, regardless of the source declaration's dynamic-write permission. Explicit graph paths and explicitly passed references use their ordinary write contracts. A direct write to a physical graph value place keeps its type and follows the graph-write rules; it is distinct from assigning a protected execution binding.

<a id="shadowing-levels"></a>
<a id="inline-declaration-control"></a>
#### 17.3.7. Declaration scope

A lexical level may contain same-name declarations. An ambiguous reference uses `(i)name`. Assignment writes to the selected existing place. An inner declaration creates an own place and shadows the outer one. After leaving the inner level, the outer place is visible again. A future CODE local is not hoisted before its source position.

Repeated execution of one source declaration—in a loop, another activation, or an accepted declaration form—is ordinary execution, not a duplicate declaration. Its initializer and DATA reuse retain their normal timing.

Repeated named fields remain distinct occurrences. For example, `S\(1)func()` calls the second field named func if its value is callable. Stored occurrences and execution-frame variables retain their own places and access rules.

```lmx
Worker:
    work:
        x :int 5
        if: x = 5
            int: missing seen := missing
```

The name missing has no available lexical or permitted dynamic source in this example. Its new place retains the distinct `uninit:int` type; ordinary int admission rejects consumption when initializing seen. `missing :int 9` permits the use and leaves outer x at 5. When an initialized active DATA place exists, binding uses its value even if the graph declaration is empty. The [frame-value example](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3) shows this read without an explicit argument.

<a id="binding-decisions"></a>
<a id="binding-observations"></a>
#### 17.3.8. Reading the result of a binding

The following cases summarize which value and address an expression observes.

| Situation | Result |
| --- | --- |
| An input `context: x :int` receives 5 from the caller and the method writes 9 to it | The method now has 9 and the caller still has 5. |
| An external declaration with `context` selects a writable place in the caller | An admitted write changes that place immediately. |
| Fallback retains an own working value | A bare write changes the working value; the graph source remains separate. |
| `@x` in these cases | Addresses the own place or the selected caller place respectively. |
| Only the receiving declaration has `context` | Reading and filling an own place are allowed. A direct write to the caller is refused. |
| A nearer source is unmarked and a more distant source has `context` | The nearer source remains selected. |
| Sources for an ordinary input | Explicit actual, then active lexical frame value, then default, then permitted contextual lookup. |
| An inner declaration shadows an outer declaration with `context` | The inner declaration determines the permission. |
| Unused computed default, or default replaced by an actual | It is not executed by an entry-wide pass. |
| Reference reassignment through a transparent binding | Changes the selected reference cell, subject to its write contract. |
| A nested call or cleanup observes an admitted transparent write | It sees the change immediately. |

A call selects one target, applies Expression grouping and performs each needed evaluation once. Lmx values follow the same rules. Hidden binding does not select the target or signature. A named signature compares ordered input and result requirements; a structural model supplies field names and types, from which Consumer selects the fields it uses.

<a id="own-default-root-example"></a>
#### 17.3.9. Two bodies with a common header

This fragment defines callable bodies as data. An already running program or handler can call `Main()`; the name itself has no startup role.

```lmx
seen :int 0
x :int 5
C:
    \seen := x
Main:
    x := 9
    C()
```

`Main` sets its own `x` to 9. In `C()` this value fills the input `x` of `C`. The explicit write to `\seen` stores 9 in the graph. Using `C(x := 12)` would store 12 in `seen`. In either case `Main` still sees 9 in its `x` on return and the graph still holds 5 in `x`.

An explicit `\x` write instead changes the source graph slot. A later independent execution, after the active DATA frame has ended, starts from its ordinary current sources. A root declaration alone creates no permanent process-global frame.

<a id="required-receiver"></a>
#### 17.3.10. An explicit actual on every call: `required`

[`required`](LMX_semantics_guide.en.md#required-explicit-actual) requires **an explicitly supplied actual for the corresponding input on every call**. A DATA value or computed initializer, a retained active-frame value, lexical binding, dynamic filling, and a preceding assignment do not substitute for that supply. It constrains the origin of an input in this call; it is not an initialization or truthiness check on the current value. Explicit zero satisfies the supply requirement; ordinary type and value admission still applies separately.

**In DATA**, `required` demands an explicit argument by position or name. The check takes place before CODE starts. If the argument is missing the call fails immediately, without evaluating initializers.

Even if an earlier call received a number explicitly, a nested or repeated call must receive its own required argument explicitly.

**In CODE**, `required: a` checks the visible input `a` of this call only when execution reaches the line. Assignment, a default or a binding to another place cannot supply the missing argument.

A CODE local has no incoming argument. The type check on use detects an uninitialized `uninit:T` value. Using `required` on a local cannot establish that it is ready to read.

The forms `required: a :int`, `required: a` and `required: a b` follow normal visibility rules. Checking an outer input does not force every nested method to take an argument with that name. A wrapper preserving the method contract must also preserve an omission.

```lmx
F:
    required: a :int 5
    return: int
    f:
        return: a

G:
    a :int 5
    return: int
    g:
        required: a
        return: a
```

| Separate call | Required outcome |
| --- | --- |
| `F\f(7)` or `F\f(a := 7)` | Returns 7: the actual is explicit |
| `F\f(0)` | Returns 0: explicit supply is not a truthiness check |
| `F\f()` | Refuses before CODE; default 5 does not replace the actual |
| `G\g(7)` | Returns 7; reached `required` observes explicit supply |
| `G\g()` | Refuses at `required`, although its own value is 5 |
| A new `F\f()` while DATA remains active after `F\f(7)` | Refuses: this call supplied no actual |
| `required` on an input obtained only lexically or dynamically | Refuses at the applicable DATA/CODE check point |

Inputs without `required` are optional. They can use explicit arguments, values from the active lexical frame and their own data. Only a receiving `context` declaration also allows lookup in the caller.

Source-graph `uninit:T` does not prove that the active frame place has no value. If no admitted value exists, consuming `uninit:T` where T is required is rejected by ordinary type checking; an additional `required` mark is unnecessary. Checks and diagnostics follow the [common L2/L3 rules](#argument-compatibility-stage).


<a id="call-frame-20261115"></a>
<a id="path-reads-no-execution"></a>
<a id="computed-field-address"></a>
#### 17.3.11. Initializers, names, and explicit paths

Call entry supplies arguments to the selected DATA places and, in the frame of the called method, evaluates the computed defaults of the unsupplied inputs that the method reads. It has no separate pass that executes every initializer or gathers future CODE locals. Then the first reached CODE instruction executes. If `mark()` is followed on the next line at the same level by `y :int makeValue()`, `mark()` precedes `makeValue()`.

A ready primitive declaration is already a typed value record. A computed declaration retains its written expression. An unused computed input does not execute. A computed input that the method reads, by its name or by `@x`, obtains its value at the entry, as said above; a computed CODE local obtains it when its declaration is reached. Subsequent reads use the current value. This local state remains separate from the graph.

Explicit paths inspect the written record. Given `field :int 5`, `D\field` yields the stored int value. Given `field :int f()`, the graph retains the original computation at `D\field`: the path returns that record and does not call f. Likewise, `D\S` for `S: merge: A B` reads the written Structure without performing merge. Evaluating a path's base, index, occurrence, or slice bounds remains ordinary expression work; it does not execute the selected record.

Taking `@x` for computed input `x :int next()` obtains x's value and addresses its local int cell. Taking `@(D\field)` addresses the singleton declaration record in the graph. Both follow ordinary lifetimes.

A computed callable place illustrates the distinction. With `fptr :@ getFuncPtr()`, a reached `fptr("hello world")` first obtains the callable from `getFuncPtr()`, then invokes it. `fptr := 0` changes the namespace place. The source declaration is a Structure without a ready value payload, so writing into it as though it were a pointer leaf is rejected. A pointer declared with a ready value, such as `fptr :@ @target`, has a pointer value place to which an admitted null address can be assigned while keeping its type.

Positional actuals and explicit outer names map to receiving places by the common call rules. A declaration-form actual stays the accepted Structure assigned to its mapped position; its internal name does not replace a same-named formal. Its later execution uses the established receiving places and normal reached-initializer timing.

<a id="binding-executors"></a>
#### 17.3.12. Preserving places across native and interpreted calls

The call combinations native to native, interpreted to native and interpreted to interpreted preserve the same logical type, owner, initialization state, and write target.

At any depth, declared inputs and locals belong to their call. A lexically bound free name accesses the outer owner’s actual place directly, without a temporary copy or write-back.

Choosing the mode at `endturn` does not change the caller’s context, the selected places or the meaning of `x`, `x := value` and `@x`.

Types and access restrictions belong to the selected places and elements. Choosing the mode at `endturn` does not extend their lifetimes. A suspended producer retains its bindings; a later caller of `next` does not replace them.

<a id="system-receivers"></a>
### 17.4. Inspecting and preparing a graph

The system package is written `sys.*`, and its fields are `sys.check`, `sys.c\layout`, and so on. Package spelling, `import` and `include` are described with [path steps](LMX_grammar.en.md#field-paths-and-updates).

`length` is globally available, and `parent` is ordinary structural navigation. In the following examples S names an available Structure; `@S` passes a reference to the whole object.

| Operation | Purpose |
| --- | --- |
| `sys.check(@S)` | Check names and statically known requirements for the selected calls and the data affecting them. |
| `sys.checkL3(@S)` | Check whether the selected body belongs to L3. |
| `sys.translate(@S)` | Produce L1 text and diagnostics, returned as an ordinary Structure with `l1` and `errors`. |
| `sys.compile(@S)` | Run the requested construction/checking, L1/C generation, build-test, machine-compilation, and registration chain. |
| `sys.toLmx`, `sys.fromLmx` | Serialize current graph state and parse LMX. |
| `sys.endturn()` | Reach the turn boundary under the execution contract. |

Semantic checking follows the calls being compiled and their data requirements. Other graph records remain data. Preliminary `sys.check`, `sys.checkL3` and `sys.translate` do not launch the application, computed initializers or `test`. An actual `satisfies` call runs any `test` and caches the result; preliminary description inspection does not replace it.

`sys.translate` produces L1 without installing machine code; an error leaves no completed L1 result. An explicit `sys.compile` also runs build tests and installs a native implementation on success. The stage order is described [below](#explicit-compilation).

Other members include `sys.native`, `sys.storage`, `sys.descriptor`, `sys.capacity`, `sys.resize`, `sys.reserve`, `sys.assert`, `sys.indexof`, `sys.changeParent`, `sys.name`, `sys.priority`, `sys.eval`.

<a id="explicit-compilation"></a>
### 17.5. Editing a graph and installing machine code

Graph editing, frame state, and native installation have different timing:

| Operation | Immediate effect |
| --- | --- |
| Explicit graph write | Changes the addressed graph. Direct graph reads see that change. |
| Write to an established frame place | Changes that place and its actual aliases. |
| `sys.compile(@S)` | Prepares a native implementation through the compilation and test contract. |
| `sys.endturn()` after successful compilation | Reaches the boundary at which the prepared machine update becomes available to the next entry. |

Graph edits do not refresh already selected frame values or descriptions. They also do not invalidate native entries, track reverse code dependencies, or compile automatically. Before the turn boundary, interpreted and existing native code need not observe an edit at the same time. Guaranteed use of the new native implementation requires explicit successful compilation and the boundary.

The build path through L1 and C99 is:

1. Construct the pure graph grammatically from supplied source, or use an already supplied graph.
2. Check the calls being compiled and the data affecting them, then generate L1 and C99.
3. Interpret the required build-test methods on the graph being accepted.
4. On success, compile machine code and register its native descriptor.
5. For a runtime update, accept the prepared installation at `endturn`.

Compiling does not launch the application's entry. Tests follow their ordinary method and call contracts; this is not a recursive search that executes every DATA `test`. A failed test stops machine installation but does not roll back effects of already executed test code. When isolation is needed, the test constructs or copies the data it needs explicitly.

A runtime backend such as SLJIT follows the corresponding contract—graph preparation, interpreted tests, machine compilation and registration, then the boundary—without requiring C text or an external C compiler. `sys.translate(@S)` has its separate result contract: L1 text and diagnostics. It does not become a hidden consequence of calling or editing a Structure.

A native descriptor is an ordinary Structure describing machine variants/signatures, module and entry references, and any generated L1/C paths. An arena service table maps Structure addresses to those descriptors. `sys.native(@S)` reads that mapping without executing S. The table is LMX data; the compiler does not add a native field to the compiled Structure's parent/length/storage header.

A dynamic call in a native Thread uses a registered variant of its target. In an interpreted Thread the interpreter executes the body or calls that variant. A known direct C call is part of its compiled caller. Recompiling only the callee does not rewrite that older caller; explicitly compile a common unit containing the needed callers and targets. Existing machine activations, including their cleanups, finish before their code is released.

<a id="direct-access-cache"></a>
<a id="flush-receiver-contract"></a>
<a id="activation-history"></a>
### 17.6. Visibility of writes and activation lifetime

Aliases of one runtime place see its sequential writes. Paths selecting one graph cell see its current content. Two distinct graph slots that once contained the same pointer remain distinct writable slots: replacing one does not retarget the other.

Neither DATA nor CODE frame values are automatically published into the graph. Transparent writes already change the caller's actual place and need no copy-out. Only explicit graph operations change the graph. Message publication and exposing a constructed result have their own contracts.

Each recursive call owns its inputs and locals. References can share a target. `return`, `throw`, `finally`, `retry` and `yield` add no write-back. [Storage for returned locals](#method-reference-assignment) is automatic.

<a id="endturn-receiver"></a>
### 17.7. Ending the current turn

`sys.endturn()` exits to the current turn's ordinary boundary. It propagates through nested calls and runs their registered cleanups. An ordinary `catch` does not intercept this system exit. The call does not return to its site and stores no continuation to resume there.

After cleanup, normal end-of-turn processing runs. This method does not itself change `running` or `success` or declare the Message completed. If another turn is scheduled, it begins at the ordinary entry. After successful explicit compilation, that next entry uses the prepared machine update; `endturn` by itself neither detects edits nor starts checks or compilation.

### 17.8. One graph and the lifetime of working state

Execution reads the program's single graph and creates working state: local values, bindings, registers and temporary traversal maps. A namespace relates working places and references to the existing graph. Graph data remain in their storage, while working state has the lifetime of its activations. New values are created at the program's explicit request, including through construction, `copy` and `merge`.
