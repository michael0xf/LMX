# Lingvamyxa (LMX): language semantics

The [grammar](LMX_grammar.en.md) describes LMX notation, this book describes its meaning and execution, and the [guide](LMX_semantics_guide.en.md) illustrates the rules.

## Contents

- [0. One notation for data and programs](#scope)
- [1. Language levels and execution](#language-levels)
- [2. Values and their descriptions](#values)
- [3. Structures, Frames and names](#identity)
- [4. Written forms and their boundaries](#construction)
- [5. How a method gives a form meaning](#resolved-head-consumption)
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
- [17. Runtime names, DATA and activations](#dynamic)

<a id="scope"></a>
## 0. One notation for data and programs

Lingvamyxa (LMX) uses one notation for data, executable expressions, descriptions, queries and messages. A **Structure** is an ordered collection of fields; a field is one item in that collection. Its value may be a primitive, such as a number, or a reference to another Structure. References connect the Structures into a graph.

Syntax builds data; a **method** gives it meaning. A method is an operation that determines how to use its arguments: read a value, introduce a name, inspect a description or execute a body. These rules of operation form its **contract**. A Structure does not execute merely because it exists.

### 0.1. Structural data

Structures represent records, configurations, tables and program bodies. Nested fields define a hierarchy. A table method groups consecutive fields into rows according to the column description.

The [grammar](LMX_grammar.en.md) illustrates these forms with a tree and a table.

### 0.2. Overlapping marks and documents

**Mix** adds marks whose ranges can overlap. Several marks may apply to the same source position without having to form one nested tree. The parser retains the marks. A document method reads them together with the fields and rows. The [Mix section](#mix) describes mark processing and navigation.

### 0.3. Executable expressions

A program uses the same Structures for calls, calculations, branches and stored state. Both data and executable bodies have the common array-based representation; every executable body is a complete abstract expression. A lexical parent records a Structure’s immediate enclosure. These parent links organize Structures into a forest, while other references connect that forest into a dynamic graph. The same organization extends from local objects addressed in memory to remote interactions with composite addresses.

<a id="program-representation"></a>
<a id="no-working-graph"></a>
<a id="graph-and-methods-binary"></a>
### 0.4. One program graph

The program consists of its complete LMX graph and compiled methods. The graph remains available for interpretation, inspection, editing and further compilation. It retains Structures and typed primitive leaves, including records used as operators, modifiers and calls during execution.

Building the **pure graph** is a grammatical operation. It may hold any grammatically valid Structures and literals, including stored fragments that affect no call being compiled or executed. Semantic rules apply to calls and the data affecting them during compilation and execution. The mere presence of other data is not an error. The body of a call being compiled still receives ordinary semantic analysis.

The program changes and serializes the graph through explicit operations. The state of an individual call is stored separately from that graph.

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

The interpreter for L2 and L3, and compiled L3, apply the maximum language checks. After compilation, compiled L2 runs `satisfies` only when the program calls it explicitly. See [`satisfies`](#admission) and [machine operations](#external-runtimes).

### 1.2. Interpretation and compilation

The interpreter executes the LMX graph; the translator builds machine implementations of its methods. A call uses a suitable registered native implementation. If none is available, the interpreter executes the selected body.

A source file is itself a Structure. Its execution starts at the beginning of that root; `Main` and `start` are ordinary names, not alternative entry points. The detailed root and activation rules follow after [messages](#messages), in [runtime execution](#root-entry).

<a id="values"></a>
## 2. Values and their descriptions

A **primitive** is a direct value such as an integer, a floating-point number or an address. A **Structure** organizes fields that can refer to such values or to other Structures. An **Array** stores an ordered sequence of elements under one element requirement. A rectangular Array keeps its elements together; nesting graph objects is a different relationship.

A **place** is a storage cell for a value. A type description specifies the expected properties, such as an Array’s element type and dimensions or a method’s inputs and result. **`satisfies`** checks compatibility. **Consumer** is the expression using the supplied fields; those are the fields checked. The conversion table determines primitive compatibility. A **signature** specifies input and result types in order. The full algorithm is described under [`satisfies`](#admission).

A reference keeps the identity of its target. The special **lmx link** refers to the Array representing a Structure. In an evaluated expression, its contents are grouped within their own region; the receiving method obtains a value or reads fields under its contract. An ordinary **pointer** has separate target-passing and assignment rules. `@link` explicitly produces the ordinary target pointer. The full [link and pointer rules](#lmx-link) follow after calls.

### 2.1. Values and type descriptions

Runtime values are allocated in storage regions called **arenas**. In the representation diagram `{type value}`, `type` holds a **TypeRef** to the immutable description of the complete type, and `value` holds the value bytes. The description is **canonical**: equivalent requirements within one context share one description. An application can state additional requirements on the value explicitly.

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

During expression evaluation, the grouper removes single-element wrappers until it reaches an atom or the empty or multi-field group itself. Such a group remains one argument. The source graph keeps everything as written, and a typed Array keeps its type and dimensions. If a method expects a type description (TYPE), data (DATA) or a whole object (WHOLE), it reads the argument in that role. Only the occurrences it needs are evaluated, without repeating values or effects already obtained. The [grouping examples](#expression-structural-grouping) show both cases.

`None` is defined by the receiving type. A type without a definition of `None` does not admit it. There is no universal missing-value encoding, and `0` remains numeric zero and logical false. For example, a Boolean profile may use the range −1…1 with `None = −1`, false = 0, and true = 1; that profile does not determine other types' representations.

Text, image storage, decimal notation, and machine words become values of the same graph when a method recognizes or decodes them. Format names do not introduce additional fundamental value categories.

<a id="uninit-zero-payload"></a>
An uninitialized primitive is represented by a record of a distinct absence type. For example, `int: x` retains the `int` requirement, but its graph record contains only a TypeRef to the canonical description of an absent `int` value and **zero value bytes**. It contains neither an unspecified integer nor a reserved cell for a future `int`. Initialized `0`, initialized null pointer `0`, and uninitialized absence are three different cases. This distinction matters when writing a local variable of a call and when addressing the source graph directly.

<a id="type-reference-layout"></a>
### 2.3. Where a value's type is stored

Every tagged `{type value}` record begins with a **TypeRef** pointing to its immutable system type description. The description is canonical: within one context, equivalent complete requirements are normalized and share one description. TypeRef stores its address, so that description can be read directly.

For an initialized tagged record whose payload begins at byte address `p`, its TypeRef cell is immediately before the payload:

```text
TypeRef cell address = byteAddress(p) − LMX_POINTER_SIZE
LMX_POINTER_SIZE      = sizeof(TypeRef)
```

The formula describes the record layout in memory. `LMX_POINTER_SIZE` is the platform size of a pointer to a type description; this is not LMX address-operation syntax.

An explicit ready field address such as `@S\x` can identify that payload address. Bare `S\x` normally supplies a value. An absence record has no payload address from which to step backward. Dense Array elements and arbitrary native locals do not acquire individual TypeRef prefixes: their container or place already supplies the type contract.

Within one context, references retain ordinary ownership and lifetime. Restoration in another context finds or creates shared canonical type descriptions and relocates the references to them. Native modules use the same TypeRef representation.

<a id="descriptions"></a>
### 2.4. Describing and converting values

An application can express a value's requirements as an ordinary Structure and pass that description explicitly. The application model is stored separately, while the value's TypeRef identifies its canonical system type description. A primitive can be checked against different models while retaining its own value record.

A description distinguishes **meaning** from **machine representation**. Meaning can be a count, integer, rational number, profile-precision number, complex number, atom, address, opaque resource, or absence of content. Representation specifies width, signedness, range, and target spelling. Equal storage does not imply equal contracts: Boolean and int8 can use the same representation while allowing different values.

A profile describes these properties with fields such as `cell`, `semantic`, `numeric`, `integer`, `floating`, `reference`, `opaque`, `width`, `signed`, `range`, `spelling`, and `convert`. The profile chooses the names. The conditions in `test` run during `satisfies`; the presence of `range` or `width` alone performs no check.

The numeric contract chain is flag → nonnegative integer → integer → rational → profile-precision number → complex number. Nonnegative integers include zero. Addresses, atoms, and opaque resources have separate contracts. `unit` is an empty Structure; `void` means no cell content. A machine floating-point type does not represent the mathematical set of all real numbers.

<a id="double-type"></a>
### 2.5. Floating-point values

`double` is the primitive profile-precision floating-point type. Its representation and machine arithmetic are those of C99 `double` on the target platform. Ordinary declarations and type forms apply:

```lmx
double: x 1.5
double: pending
[3]double: margin [1.5 2.5 3.5]
```

These are separate declaration examples. pending is declared as double but has not received a value: it holds typed absence. A numeric literal's type follows the C99 rules for its spelling; a literal whose C99 type is double yields double.

In `[2][2]double: a [2 0; 0 4]`, the element type is already given on the left, so representable literals on the right initialize double elements directly. No intermediate int Array is built for later conversion. This rule applies to the written initializer; an already computed numeric value retains its own type.

### 2.6. Selecting a conversion

The conversion table specifies primitive compatibility and conversions. User Structures share the Lmx representation; `satisfies` checks the fields used by Consumer, their types and qualifiers.

A **converter** is a callable selected from type descriptions and their composition. Checking its availability does not run the conversion. Calling it performs the conversion and checks the specified range, representation, precision and other conditions.

For example, an available converter can admit `u16(255) → u8`, while `u16(256) → u8` fails for range rather than wrapping to zero. Converting `1.5 → i32`, or accepting an in-range loss of precision, requires an explicit numeric-profile rule. Proven range inclusion may avoid a redundant machine instruction without weakening the semantic requirement.

Descriptions can be composed with ordinary `merge`. A compatible later model field replaces the corresponding earlier slot; a new field is appended. Fields describing width, range, or spelling do not create arithmetic operations by themselves: those operations are callable expressions. Likewise, an opaque `FILE` identity does not prove that reading or closing a resource is valid; the receiving `File` contract supplies those requirements.

An isolated actor owning its graph is called a **Message**. Its context contains type descriptions, names and a conversion table. The same type name can identify different types in different actors.

<a id="conversion-context"></a>
### 2.7. An actor’s type context and conversion table

Each actor has its own conversion table. A child actor inherits its parent’s table. Sending a Message to an unrelated actor does not transfer the sender’s table: the recipient uses its own. The context also contains type descriptions and their names; selecting it through a machine interface is described under [external runtimes](#external-runtimes).

A symbolic type name is bound once within a Message and has that meaning at every use, including inputs and results. Calls do not instantiate the symbol afresh. A different Message may bind it differently.

Several inputs and the result can refer to the same type name. Structural genericity needs no separate template: Consumer specifies the fields and operations it uses.

To convert a primitive, a method uses a permitted route from its actor’s conversion table. Without such a route, the conversion is rejected. An argument is converted to the input type before the body executes; the result is converted separately to the receiving place’s type. A cached route must retain the same selection.

<a id="identity"></a>
## 3. Structures, Frames and names

A Structure has direct fields in a definite order. A field may point to another Structure, and the target has an actual lexical **parent**. These parent links form the lexical trees; additional references can connect them without changing a target's parent. Field order, object identity and the spelling used to reach an object are therefore separate facts.

### 3.1. Identity and lexical ownership

Two equal values need not be the same object. A live Structure, Array descriptor, or local Message retains its physical address, which identifies that object inside the process. Storage can grow by adding regions without moving existing records. Array element storage may be resized separately from its stable descriptor.

A lexical parent tells where a Structure belongs in its tree. Storage ownership tells which execution/storage owner is responsible for its memory. These relationships are independent. Attaching another Message's storage preserves existing lexical links; it neither turns the adopted root into a lexical child nor inserts a reference to it into the recipient's root.

When executed, `independent` cuts the constructed value’s outer lexical link. Dynamic argument lookup has a separate purpose: obtaining allowed inputs from the caller. Neither operation redefines object identity or memory ownership. Hierarchical index-chain addresses belong to the [distributed placement model](#mix), rather than to local identity.

### 3.2. Frames

A **Frame** is a way of writing a Structure with a head and a body. For example, `f(1)` records Structure f containing one atom, 1. The record is not marked as a call or declaration: its use depends on its semantic role.

When that form is reached as executable code (**CODE**), its head selects a method and its body fields supply the arguments. The method may read them as values, declarations, expressions or a body retained for later execution. Thus `print("Hello World")` and `print: "Hello World"` call print when executed; outside that role they remain Structures containing a text field.

A **namespace** binds names to places during graph traversal and execution. The address-to-name table stores graph-record names; the namespace uses them for lookup.

<a id="fields"></a>

### 3.3. Exact names

A written identifier's key contains its length and every original token byte. Case and Unicode bytes are preserved. Backticks that shield a token are part of its name: `x` has bytes `78`, while the token `` `x` `` has bytes `60 78 60`. The token `` `a+b` `` is one five-byte name.

Built-in, user and imported names use the same comparison rules. **Interning** stores equal spellings as one shared string in the name table.

The address-to-name table answers which name a graph record has and stores names outside the value cells. A namespace answers a different question: which place a name denotes during the current traversal. Its resolution results are not stored in that table. Copying a graph transfers record names and interns their spellings in the receiving context; anonymous fields remain anonymous.

<a id="field-name-keys"></a>
### 3.4. String keys

Some system operations select an object by a name supplied as a string. For example, `sys\priority("+")` queries the priority of the operation named `+`. The key consists of the length and bytes of the `[]char` value; the double quotes delimit the string literal. A computed string is used in the same way, and its expression runs once. The [`sys\priority` contract](#expression-priority) determines where to find the operation and what result to return.

When an operation accepts one name, the entire string value forms one key: for example, `"A\\B"` supplies a name containing a backslash. A byte with code 0 (NUL) is invalid in such a key and is rejected before lookup or registration. A zero-length name, a name consisting of two backticks and absence of a name have distinct representations. These rules belong to name operations; ordinary string data retain their own type and contents.

<a id="primitive-declaration-is-the-element"></a>
### 3.5. Compact primitive records

The form `int: value 5` is a **terminal primitive record**: its type and value are complete, so it can be stored compactly as `{int 5}`. Inside S, the path `S\value` reaches this record directly. The type int has not disappeared: the record retains it through TypeRef. The name value belongs to the field's storage cell, or slot, which holds the address of the record in the arena.

This representation retains the information needed to reconstruct the corresponding LMX Structure and interpret it in the chosen role. Compact storage does not mark the record as an executable declaration. The form `int: value other` instead remains a full Structure because it is not a terminal primitive. Likewise, `int: x f()` retains an int Structure with fields x and `f()`; the path `S\int\x` reads its record without calling f. When consumed as a declaration, the form supplies an int-place requirement and evaluates the initializer when execution needs it.

An uninitialized primitive record contains only a TypeRef to its absence description, with no value bytes. Records used as modifiers or calls also retain their written structure, so paths can contain `S\dynamic\x` or `D\if\y`. A slot update changes what the slot holds, not its name. An element store does not append a field or implicitly resize the Structure.

<a id="construction"></a>
## 4. Written forms and their boundaries

Grammatical parsing builds the written Structure and determines its field boundaries and order. Compact, short and vertical forms express those fields in different ways. The selected method gives them meaning. Simplifying wrappers during Expression evaluation belongs to semantics and does not change the stored Structure.

Parentheses form an ordinary bounded Structure. Its consumer determines whether it serves as data or an executable body. The body of `f()` is empty, while `f(())` contains one empty group. Calling `f(())` passes that empty group as one argument.

A semicolon follows its common rule inside a bounded body: `(1; 2)` and the body of `f(1; 2)` each contain two unnamed one-element Structures. If a short form is open, `;` closes it. Otherwise it separates unnamed Structures in a block or bounded body. The [separator grammar](LMX_grammar.en.md#separators) describes their construction.

### 4.1. What the source graph contains

<a id="complete-source-graph"></a>
The source graph keeps the written Structures, their fields and retained comments. Their role determines whether they are used as data, declarations, method applications or expressions. Constructing the graph does not execute them: `int: x calculate()` retains the written `calculate()` Structure. Reading its path inspects the record without running calculate.

A terminal primitive record has a compact representation. In `int: count 7`, the containing slot refers to the arena record for the initialized `int` value, and the name table associates `count` with the slot. Thus `S\count` selects the value itself. Ready pointer values have the same primitive treatment. Their declared pointer type and stored address remain distinguishable from the address of the pointer variable.

Forms used as calls, modifiers, `import`, `copy` and `merge` remain written Structures after their results have been obtained. Execution changes working places or produces explicit result values while preserving the program’s source graph.

Source boundaries also matter when reading or printing a graph. A blank physical line closes all open blocks and resets the level to 0, as `---` does at level 0. It is therefore not inserted as formatting inside a continuing block. Protected text and paired delimiters follow the grammar rules for [structural boundaries](LMX_grammar.en.md#levels).

The selected method assigns a role to each field of the constructed Structure and determines which fields to evaluate.

<a id="resolved-head-consumption"></a>
## 5. How a method gives a form meaning

Syntax builds Structures; methods give them meaning. A method reads an argument as a name, type description, value, place, declaration or retained body. The method assigns that role, regardless of whether the argument looks like code.

During execution, names refer to **places** that can hold values. The current **namespace** records which place a name denotes. These working places must be distinguished from the fields of the stored program graph: changing a local variable need not change its source declaration.

For an executable Structure `C`, **CODE** means the selected body, and **DATA** means the Structure supplying its input declarations and result description. The call relation is `DATA = parent(C)`; a target without a parent has no DATA. These are roles, not additional kinds of object or special user variables. A runtime **activation** consists of the working state of a call; it is different from a syntactic Frame. [Calls and DATA](#callables) explain this relationship in detail.

The working places used by an activation form a runtime **frame**. Several CODE activations can use retained DATA places under the [call model](#method-parts); neither the frame nor its current values replace the source Frame.

The role also determines a modifier’s action. `const` fixes a binding, `immutable` protects a value, and `independent` cuts an outer lexical parent when constructing the value. `required` demands the corresponding input's explicit actual on every call; receiving `dynamic` permits an input from caller context. Their contracts are developed under [qualification](#qualification) and [runtime binding](#dynamic). The contextual name [`node`](#node-context) denotes the executing method’s lexical environment.

### 5.1. Form first, meaning second

The complete head and body are constructed before semantic use. Their order and boundaries are already set by the source: a method’s name, signature or category does not allow it to take neighboring arguments outside those boundaries.

When the form is used as an operation, ordinary name resolution finds its head. The surrounding semantic role and the resolved method’s contract determine what to do. A method may declare a place, read a type, describe a signature, execute a body, supply a value, or supply a sequence of fields.

A name supplied to identify an entity does not invoke it. For example, the left side of `SumSignature :: description` names the new signature, while a name in `catch` selects the failure to handle. Both positions use the written name without executing a same-named object.

<a id="receiver-context-invariance"></a>
**An expression is consumed as CODE when evaluated.** The ordinary user Structure `f(1)` in that role calls f with argument 1. In DATA or stored graph content, it remains Structure f containing atom 1. System methods likewise act when consumed in the corresponding semantic role: `::` reads a signature description, a modifier processes its supplied form, and `return` describes a result in DATA or returns a value in CODE. Merely storing these records performs none of those actions.

Even when an operation executes as CODE, its arguments can play different roles. NAME is a written name, TYPE a type description, DATA data or declarations, VALUE a value to evaluate, and PLACE a location to access. A body intended for later execution is passed as a retained expression. Grouping determines which occurrences belong to the operation; the method determines how to read them and which to evaluate. Inspecting a source record, signature or path does not by itself execute anything.

<a id="data-code-roles"></a>
### 5.2. DATA describes; CODE acts

DATA and CODE are roles of Structures, not permanent Structure kinds or reserved user names. At a call, the selected Structure is CODE, and its actual parent supplies DATA: input declarations, defaults and the result description. Resolving its name under a modifier does not change that parent.

| Written form | When read as DATA | When executed as CODE |
| --- | --- | --- |
| `S()` or `S:` | Empty Structure S | Call the selected S without actuals |
| `S(D)` | Structure S containing one field D | Call S with the written actual material |
| `int: x 6` | Describe the int place `x` | Reach the declaration method for local `x` |
| `x := 6` | Retain the written assignment expression until consumed | Assign the existing place `x` |
| Bare `S` in a whole-value position | Read its selected value/reference | The whole-value contract still reads that value/reference |

A numeric value or null pointer cannot be a call head. A call consumed for its result needs the applicable DATA result description. Merely obtaining a callable's address does not execute it; explicit `S()` does.

An ordinary user form in DATA retains its content rather than validating that content as executable code. Unknown atoms can remain data. When a call is compiled or executed, its actual DATA and selected CODE are analyzed or consumed under the ordinary rules. An invalid call is rejected there, without making the corresponding raw graph impossible to construct or inspect.

<a id="pure-graph-and-execution"></a>
### 5.3. Reading a form and executing it

A stored `const`, operator, initializer, or expression in `[]` remains a source form until a method consumes it under the appropriate contract. A raw path or index can inspect that form without executing it. CODE applies a reached modifier or operation to the current working places; a DATA consumer reads declarations according to its DATA contract.

A terminal primitive is represented directly by its type and value rather than by an additional Structure wrapper. An uninitialized primitive has its type information and no value bytes. This compact representation still preserves the declaration. A graph field and an activation's working place remain distinct even when their initial values agree.

<a id="l3-receiver"></a>
### 5.4. Recognizing and executing methods

Before execution in L3, the selected operation is checked for L3 support. An unsupported operation fails. Having its machine address does not switch execution to L2.

A simple head selects a method by name; a composed head is resolved as an expression. This applies to both user methods and system operations, including `for`, `=`, `**`, `::` and `merge`. The selected method accesses places available in the current namespace.

The simplest script body is therefore an ordinary method form:

```lmx
print: "Hello World"
```

<a id="receiver-structure-sequences"></a>
#### 5.4.1. A whole Structure and a sequence of its fields

If a method accepts a sequence of declarations or fields, it reads the supplied Structure's immediate fields in order. The source may be an anonymous Structure or a reference to a Structure describing DATA. It reads that level: a nested model or a structured return description remains a separate field rather than becoming extra sibling declarations.

`::` uses that common DATA reader for a signature's declarations. Modifiers use it under their own DATA contracts. A consumer requiring a whole TYPE, structural model or value instead receives that object whole. Reading a sequence preserves field identities, order and lexical owners and does not execute formal initializers.

`import(@A @B)` reads eligible root constant declarations from its explicit sources in source order. Ordinary Structure declarations and named signatures are constant declarations; ordinary variable declarations are not imported. A root constant declaration remains eligible under a modifier. Imported declarations retain their targets, content and original parents. Repeated named fields remain valid graph occurrences and use explicit occurrence selection. The duplicate-variable prohibition applies when preparing a call's DATA or compiling or executing its CODE. Nested import supplies the surrounding consumer. A computed producer is evaluated once when demanded; the consumer reads its result under the applicable field-sequence contract.

#### 5.4.2. Anonymous bodies

An anonymous Structure has no callable head. A standalone anonymous CODE body runs in place in the current activation, with ordinary nested visibility. It does not create a function call or a new activation. In a value, DATA or retained-body position, the receiving contract determines how its contents are used. Its boundary neither evaluates every contained operation early nor suppresses an operation that the consumer actually needs.

```lmx
Holder:
    return: int
    anon:
        int: r 0
        ---
            int: q 4
            r := q
        return: r
```

Here `Holder\anon()` returns 4. The nested anonymous block updates `r` in the current activation. A standalone empty group does nothing. A group on the left of assignment instead supplies a sequence of destination places.

<a id="receiver-args-only"></a>
### 5.5. Declaring a typed place

In a declaration, the type occupies the method-head position, and the arguments give the name and optional initializer. In `int: x 5`, for example, the head int gives the value requirement, x names the place, and 5 is its initial value. The head can also specify a compound requirement, such as an Array's element type and dimensions.

| Form | Declaration |
| --- | --- |
| `int: x 5` | An int place `x`, initialized to 5 |
| `int: x` | An int place with no initialized value |
| `@: p @Object` | A universal pointer initialized with Object's address |
| `@Model: p @Object` | A pointer whose target must satisfy Model |
| `@int: p` | An uninitialized pointer-to-int place |
| `[]int: values [1 2 3]` | An Array with int elements |
| `[2][5]Model: values` | An Array with the complete written fixed shape and element requirement |

The first declaration argument is consumed as NAME before lookup. An existing same-named entity cannot change that role. `:=` updates an existing place; it never declares one. Two distinct declarations of the same variable at one lexical level are an error when preparing a call's DATA or compiling or executing its CODE. Storing both records in the pure graph is allowed. Executing the same written declaration again in a loop or another invocation is ordinary repeated execution. A genuinely nested declaration can shadow an outer one.

A declaration method can also check a primitive value: `int: 54554878477838734` either produces an admitted int value in an expression or fails through the ordinary failure mechanism. This differs from the NAME role of `int: x`.

An omitted primitive initializer preserves typed absence. `nil: int` explicitly denotes that absence; `nil` can be used where its type is known. An omitted pointer initializer is likewise absent, while `@: p 0` is an initialized null pointer. A value may be compared with `nil` by its absence state; no numeric sentinel is introduced. `required` separately checks explicit actual supply for the corresponding input in the current call. An optional formal without an actual can receive permitted autofill or remain absent.

Executing an Array declaration always creates its descriptor, even when no initializer is supplied. The values of individual primitive elements may remain uninitialized. In `[]: pending` and `[]T: pending`, the extents are unspecified, so a dynamic Array is created. A declaration with fully fixed extents allocates element storage without a capacity field. Without an explicit element type, `[]` uses the bytewise storage contract introduced in [values](#values).

Named and anonymous square initializers apply the same element type checks. For example, `[]int: [1 2 3]` constructs an anonymous Array; `[]Model: [@Model @Model]` retains the accepted reference identities. An anonymous initializer adds no cast or auxiliary constructor.

Array and pointer constructors are prefixes in TYPE positions. `[5]T` denotes an Array type; `T[5]` indexes a value. `[n]T: args` is a sized declaration, whereas `T[n]: args` calls the target found by indexing T. `S\[5]T` selects occurrence 5 of a named field. In TYPE, `@T` constructs a pointer requirement; in VALUE, `@x` takes an address. `@(2)T` means `@@T`: the group specifies pointer depth—the number of successive pointer levels—not a new base-description syntax. A completed declaration Frame `@(name)` has the compact form of `@: name`.

<a id="colon-declares"></a>
#### 5.5.1. Named Structures and typed variables

In DATA, `Name: tail` describes an ordinary Structure with its written contents. Thus `timeout: ms: int: time 500` describes `timeout\ms\time`, while `i: int: 5` describes Structure i containing an int form. A typed variable i is declared by the type method, as `int: i 5`. In CODE, the outer head of `i: 5` must denote a callable; an existing numeric place i is updated with `i := 5`.

```lmx
Model:
    int: a 1
Holder:
    Model: x
```

Only `a` is a variable here. `Holder` contains a Structure named `Model`, whose content is the atom `x`. A pointer constrained by the existing Model would instead be declared by `@Model: p`.

`Struct1: Struct2` retains a reference atom to the existing Struct2. It does not identify the two names, copy fields or change Struct2's parent. `Struct1: (Struct2 a b c)` retains one anonymous group; its `a` and the field reached through Struct2 are distinct. Forward and cyclic relationships need ordinary available bases and explicit graph paths: a bare unresolved `B` in an earlier `A: B` does not turn into a reference when B is declared later.

In DATA, groups retain their written boundaries:

| DATA form | Content of A |
| --- | --- |
| `A()` | No fields |
| `A: ()` | One empty anonymous Structure |
| `A(int: x 1)` | The field x |
| `A: (int: x 1)` | One anonymous Structure containing x |

Repeating an ordinary Structure declaration produces another occurrence, including when the second one is empty. It does not call, replace or assign the earlier Structure. Those occurrences need explicit indexed selection. A declared Structure's name is a permanent binding: `Struct1 := Struct2` cannot rebind it. Use a pointer variable when the target needs to change.

<a id="ordinary-var"></a>
#### 5.5.2. `data` is an ordinary name

A user variable or Structure may be named `data`. In DATA, `data(...)` remains a Structure; in CODE, its head is used for a call. The name `data` does not automatically denote the current call’s DATA. Assignment `data := p` is valid when data is a mutable variable. The path `D\x` addresses the selected object D, while `node\x` addresses the method’s lexical environment; each path retains its own target.

A stored body retains its operations without running them:

```lmx
Context:
    int: n
    return: int
    put:
        return: n
    Batch(put: 7)
```

In DATA, Structure Batch stores the form `put: 7`. If Batch is later executed as CODE, that form calls put. The call uses a suitable native body or the interpreter over the same retained graph.

Later use of a name does not change an earlier form's role. If CODE contains `x: j`, x must resolve as a callable head there. A later `return: x`, or a caller's coincidentally named variable, cannot turn that application into a declaration or assignment. A *free input* is a value used without being declared as an explicit formal; its binding follows [the ordinary binding rules](#dynamic), without creating another graph or a persistent name store.

<a id="forms-declare-or-call"></a>
#### 5.5.3. A useful reading sequence

For a headed form, first identify its boundary and semantic role. Reading ordinary data preserves the Structure; executing CODE resolves its head and applies the selected method’s contract. A declaration method creates its place, while assignment updates an existing one. Input and local-variable names belong to the working execution namespace and do not add hidden fields to the source graph.

<a id="assignment-inside-expression"></a>
## 6. Expressions and operations

An expression (**Expression**) is an LMX Structure used as executable code to obtain a value or perform operations. The [grammar](LMX_grammar.en.md#expression) describes its four structural written forms.

Within an expression, parentheses, short form and block form are **fully equivalent**: they group the same contents. Square brackets hold Array operations in the same structural LMX representation; their contents recursively admit every written form, including nested square brackets.

The graph stores everything as written: the parser retains occurrences and nested groups. The following rules describe runtime evaluation of Expression, not changes to that graph. The receiving method determines which selected inputs to evaluate and in what role; inputs that are not needed remain unevaluated.

### 6.1. Expression grouping and demand

**Grouping** associates operations with their arguments by resolving names, applying precedence and determining dependencies between values. Each group's inner operations are processed within its own region.

When Expression is evaluated, the grouper removes single-element wrappers: `(((1)))` yields `1`, while `(((1 2 3)))` yields `(1 2 3)`. In the second case, it stops at the multi-field group itself, retaining it as one occurrence. An empty group also remains a separate occurrence. This rule does not turn a typed Array with one element into a scalar.

A binary operator is written between one left and one right operand. `(1 + 2 + 3 + 4)` contains three consecutive binary additions. Each side can be one group or Array, whose contents the selected method consumes under its contract. Separate unary operations keep their own one-operand forms.

LMX precedence extends C: every operation with a C counterpart keeps that operation's relative precedence and associativity. The correspondence follows the operation's meaning: LMX `:=` matches C assignment `=`, and LMX `=` matches C equality `==`. Additional LMX and user-defined operations extend this table. The principal priorities, from stronger to weaker, are:

| Family | Operations | Association |
| --- | --- | --- |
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

An assignment binds to the destination immediately to its left. In `1 + v := 2 + 3`, the assignment's RHS is 5; it stores 5 in v and supplies that retained result to the first addition, which yields 6. It is not assignment to `1 + v`.

| Expression | Expression result | New v |
| --- | ---: | ---: |
| `1 + v := 2 + 3` | 6 | 5 |
| `10 * v := 2 + 3` | 50 | 5 |
| `1 + v := 2 * 3` | 7 | 6 |
| `1 + (v := 2) + 3` | 6 | 2 |
| `(1 + v := 2 + 2) * (v + 1)` | 25 | 4 |
| `v := 2 - 3` | −1 | −1 |

Each reached operation occurrence runs once during one dynamic evaluation. Its consumer receives the retained result, not a later reread of a place that may have changed. A new invocation, iteration, condition check or explicit `sys\eval` is a new evaluation. No evaluation cache is written into the source graph. Plain reads do not search for later assignments: `v := v + 1` reads the prior v on the right, and `10 * 2 + 3` remains 23.

Logical operations retain short-circuiting: an unneeded branch is not evaluated. Neither `0 && (x := 1)` nor `1 || (x := 1)` writes x. A skipped call or user operation does not run later simply because traversal reaches its source record. Argument evaluation uses LMX's reached order, independently of C's unspecified operand-order cases.

#### 6.1.3. Assignment within an actual expression

A whole actual `v := expression` is named supply. An assignment nested inside another actual expression instead writes the receiving call's logical place v and contributes its value to that expression. It creates no additional actual and does not advance the positional counter.

For f with first input x and another declared place v, `f(1 + v := 2 + 3)` supplies one positional actual, 6, and sets that call's v to 5. A caller's separate v is unchanged. `f(1 + (v := 2) + 3)` also supplies 6 but sets the receiving v to 2. The necessary receiving places exist before these expressions need them.

A declaration executed inside an expression follows ordinary declaration and type-checking rules and yields its assigned value. A declaration **supplied as the actual form** is instead retained as DATA, as explained in [declaration arguments](#declaration-arguments). An ordinary `Producer()` actual remains a call.

`while` uses the surrounding activation. In `while ((c := getchar()) != EOF)`, each condition check calls getchar once, stores its result in c and compares that same result. With A, B, EOF there are three reads and two body executions, ending with c equal to EOF. `while(c := getchar() != EOF)` has a Boolean RHS and also encounters the method's named-argument contract; it is not the same expression.

<a id="expression-structure-parent-guard"></a>
<a id="operand-left-view"></a>
<a id="operand-prefix-method-policy"></a>
<a id="heterogeneous-user-operands"></a>
<a id="operand-right-only-opening"></a>
<a id="operand-storage"></a>
<a id="operand-receiver"></a>
### 6.2. User operations and grouping

To recognize an operator, `satisfies` checks whether its description matches an operator template. It first checks the binary template with left and right operands, then the unary templates with one operand. The template determines the sides from which the operator receives arguments:

| Shape | Ordered inputs |
| --- | --- |
| Binary infix | `left`, `depth`, `right` |
| Unary prefix | `depth`, `right` |
| Unary suffix | `left`, `depth` |

The operation has an explicit ready constant `PRIORITY` and a result description. Its inputs contain only the sides specified by the selected template. Each of `left` and `right` accepts one argument, including a group or Array. A structural template specifies the names and types of required fields; a positional signature matches requirements in order.

For example, the infix input description can be written:

```lmx
InfixOperands:
    @: left
    int: depth
    @: right
    const: int: PRIORITY
```

The selected operation determines each occurrence's role: VALUE, PLACE, DATA or a retained expression. Grouping selects the occurrences, and the operation obtains their contents according to those roles: a numeric VALUE supplies a number, while a PLACE denotes a writable location.

<a id="expression-structural-grouping"></a>
#### 6.2.1. Expression and array boundaries

Every group is an LMX Array, whether named or anonymous; parentheses mark its boundary. During evaluation, the grouper processes expressions without rewriting the source graph:

1. Resolve visible names and paths in their context. An lmx denoting an operator uses its admitted template, priority and argument roles.
2. The internal operations of an lmx Array used as a value are grouped within their own region. They do not capture adjacent occurrences of the outer expression.
3. When S1 and S2 denote data, the space between them in `1 + 2 + S1 S2 + 4` separates two expressions; the other spaces in this spelling remain inside those expressions. For `S1: 3` and `S2: 5`, their results form two elements of the same LMX group, `(6 9)`. Operators inside S1 or S2 do not join the expressions.
4. A computed lmx is obtained once and follows the same grouping rule. Retain completed effects; returning the reference does not itself consume its contents.
5. Single-element wrappers are removed until an atom or an empty or multi-field group is reached: `(((1)))` yields `1`, while `(((1 2 3)))` yields `(1 2 3)`. The remaining group's elements do not become separate outer arguments. The selected method determines whether to obtain a value, select a place, read fields or retain an expression; TYPE, DATA, WHOLE and whole-source contracts still apply.

For `S: 2 + 3`, `10 * S` groups as `10 * (2 + 3)` and yields 50. Likewise, `1 + 2 + S + 4` yields 12. The boundary of S protects the internal addition from the outer multiplication's priority.

In a separate graph fragment, S1 may store an incomplete expression:

```lmx
S1: 3 +
S2: 5
```

The graph itself is valid. When evaluating `1 + 2 + S1 S2 + 4`, the expression on the left requires a numeric value from S1, but its internal `+` has no right operand. The error belongs to that numeric use. S2 belongs to the second expression and cannot complete the contents of S1. Calls independent of S1 use this graph under their ordinary rules.

After inner operations are processed, `(a b c) op (d e f)` presents one group per side. The selected operation consumes each group under its own contract. To pass Structure S itself as a pointer, use `@S`.

Known material can be analyzed before execution. If a role depends on a computed lmx, processing continues after obtaining that value. The producer runs on demand; in an unused branch its written form remains data.

<a id="expression-notation"></a>
#### 6.2.2. `linear`

`linear` evaluates the expression left to right at its own level, without priority comparisons. Each nested group's contents are processed within their own region; single-element wrappers simplify under the common rule. Side count, argument roles and short-circuit behavior still belong to the selected operations.

```lmx
int: normal 2 + 3 * 4
int: sequential linear(2 + 3 * 4)
```

The values are 14 and 20 respectively. This is a change in grouping order, not a source-graph rewrite.

<a id="prepared-operands"></a>
<a id="raw-operands"></a>
<a id="expression-eval"></a>
#### 6.2.3. Selected occurrences remain under the consumer's control

Grouping selects an operation's arguments but does not execute them. A VALUE argument is evaluated once, a PLACE retains the selected destination, and DATA or a retained body is read and executed according to the receiving method's rules. When a method explicitly needs to execute retained material, it uses the common evaluator `sys\eval`. That action applies to the selected material, not to all arguments in advance.

Reading a template or signature as DATA does not execute bodies, initializers or conversions. For example, `int: x f()` describes an int input without calling f. Checking with `satisfies` is a separate operation: it runs any `test` under the [type-checking rules](#admission).

Grouping and reference transport retain the original `{type value}` records, their identities, types and parent. Array elements retain their ordinary representation; `[]@` and lmx remain distinct types.

<a id="operation-depth"></a>
#### 6.2.4. Depth modifier

The modifier `.(expression)op` supplies an `int` parameter depth to a method: for example, `a .(d + 1)+ b`, `a .(2)[*] b` or `.(d)myFunc(A, B)`. The depth expression is obtained once when the operation needs it; it does not run in an unselected branch. The parameter occupies depth’s position in the [operation template](#expression-structure-parent-guard). A method admitting a named depth argument can also receive it through its explicit call form. An outer modifier’s parameter and a function’s own argument named depth belong to different contracts.

For standard elementwise traversal, called **Map**, depth counts the Array’s traversed axes. Its total number of axes is its **rank**. On a rank-K Array, 0 selects all K axes; positive d selects the first d axes and supplies a cell of rank K − d. This traversal rejects d greater than K and negative depth. A custom method can give a negative int its own meaning without selecting standard Map; traversal restrictions do not apply to the integer value itself or to a stored graph record.

On a matrix, depth 1 supplies rows, while 2 or 0 supplies individual elements. The selected base method receives each cell without another automatic Map: scalar addition cannot accept a whole row without an appropriate contract. A row method can explicitly perform further Array operations in its body. Steps between separate graph objects do not count as axes of one Array.

An absent modifier retains the selected method’s default. For elementwise arithmetic it agrees with depth 0, while a whole-Array operation distinguishes them: `A [*] B` receives whole matrices; `A .(0)[*] B` first selects elements and requires a base contract admitting them. Reductions and methods reading TYPE, DATA or retained material also keep their own defaults.

The traversed axis extents of Arrays must match; the receiving method checks the remaining cell shapes. Original scalars add no axes and can be repeated during traversal. `$x` or `$(expression)` holds an argument whole: it is obtained once without copying and is not split by this outer traversal. The full [depth contract](../docs/spec/OPERATOR_DEPTH.en.md) describes these combinations and result assembly.

### 6.3. Looking up an operation priority

<a id="expression-priority"></a>
`sys\priority(name)` accepts one LMX string and returns the ready priority of the available built-in or structurally discovered user operation. Its signature can be described as `PrioritySignature :: ([]char: name; return: int)`. The full implementation name is `sys\priority`; declaring that signature creates no implementation.

To find the operation, the method compares the supplied string's length and bytes. Thus `"+"` denotes ordinary addition, while a string containing backtick-plus-backtick supplies a different key. Two equal strings give the same answer even when stored at different addresses. Unary or postfix use in the surrounding expression does not by itself change the priority returned for that key.

Lookup uses the same visibility and ready operation descriptions as expression analysis. `sys\priority(sys\name(foo))` reads the priority of the accessible operation foo without calling it, evaluating operands or changing definitions. An unknown, ambiguous or unsuitable target produces ordinary diagnostics. Static and runtime string lookup have the same semantics.

<a id="operand-observations"></a>

<a id="array-expression-revision"></a>
<a id="array-operations"></a>
### 6.4. Array operations

Ordinary Array expressions reuse scalar operations element by element. `a * b + e`, comparison `=`, and assignment `:=` follow their Array contracts. `.:` performs **slice assignment with broadcasting**: RHS axes align with the destination from the right, and each extent must match or be 1 while the destination shape stays fixed. See the [detailed slice contract](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values). Matrix multiplication has the distinct spelling `A [*] B`, and `A [* ()] B` forms an outer product.

Binary indexed `i:j` combines a pair operation with a reducer, an operation that folds the produced values; only multiplication defaults to addition. `[+ axis:]` sums and `[* axis:]` multiplies. Whole `[/]` and `[\]` solve their declared equations; indexed division is a separately selected operation. Shape comes from the type and access description, rather than pointer depth or an inferred array of rows.

A standalone View is an ordinary Array whose system parent supplies its source/access context. A VALUE slice keeps its copying contract. Axis maps and numerical options are ordinary Structures and method references. Lazy `a ? b : c` and `source[start:stop:step]`, including `[::-1]`, preserve their [grammar and consumption rules](LMX_grammar.en.md#conditional-slice-grammar). `fuse` consumes unevaluated source material; its contract guarantees the supported scalar-evaluation (Scalar) and elementwise-application (Map) plans with a fresh result. Other plan classes need an explicit supporting contract.

`map`, `filter`, `foldl`, `scanl`, `zip`, `zipWith`, `bind`, `traverse`, `groupBy`, and `transpose` work with dense Arrays and Structures through common access. Supplied callbacks run sequentially from left to right in one Message. Defaults, effects, and failures keep their order. `scanl` returns the seed and every accumulated value; a numeric inclusive scan has its own selected contract. Numeric reductions and optimizations preserve their declared observables.

The sequence family also includes `range`, `slice`, `reverse`, `concat`, `compress`, `any`, `all`, `index`, `count`, `replaceRange`, `splice`, `append`, `insert`, and `deleteAt`, together with `select`, `omit`, `reorder`, and `project`. `replaceRange` returns the changed target; `splice` returns the removed elements in a separate shallow container. Text replacement has a separate result contract. These operations need no new container kind or implicit conversion to an Array. Their contracts appear in [the method catalog](#functional-receivers).

<a id="whole-indexed-square-operations"></a>
#### 6.4.1. Axis lists in square operations

A square operation distinguishes an absent axis list from an explicitly empty list `()`. Absence retains the method’s default; `()` explicitly specifies no linked axes.

| Form | Axis list | Action |
| --- | --- | --- |
| `A [*] B` | Absent | Ordinary matrix multiplication |
| `A [* -> 1 0] B` | Absent | The same multiplication with output axes permuted |
| `A [* ()] B` | Explicitly empty | Outer product |
| `A [* 1:0] B` | Present | Indexed product with summation |
| `A [/] B` | Absent | Whole-Array right solve |
| `A [/ 0=0] B` | Present | Indexed division under its selected contract |
| `[+ 1:] A` or `[* 1:] A` | Present | Sum or product along axis 1 |

Axes are numbered from zero. `1:0` links the left Array’s axis 1 to the right Array’s axis 0 and reduces results over their shared coordinate. An explicit `reduce := min` parameter selects minimum instead of the product’s default summation. `0=0` retains the shared coordinate in the result, while `-> 1 0` swaps two output axes. Options and output permutation alone do not create an axis list. Unary `[* -> ...] A` uses its own geometry contract.

Bracket notation and the explicit method form `` `[]` `` follow the common method and argument selection rules. Backticks belong to the exact name: its bytes are `60 5B 5D 60`. The exact name `` `[* 1:0]` `` denotes one complete key, rather than a parameterized operation. A depth modifier supplies a parameter without changing the base method’s name. A Structure backed by `[]@` participates through its actual element types; a returned Array occupies one argument position.

<a id="matrix-operations"></a>
#### 6.4.2. Matrix operations

Square operations act on a whole matrix. Elementwise operations omit the brackets: `A * B` multiplies elements, while `A [*] B` computes a matrix product.

| Form | Action |
| --- | --- |
| `A [+] B`, `A [-] B`, `[-] A` | Addition, subtraction, negation |
| `A [*] B` | Vector, matrix or batch product |
| `A [\] B` | Find X such that `A X = B` |
| `A [/] B` | Find X such that `X B = A` |
| `A [**] p` | Raise a square matrix to the integer power p |
| `A [=] B`, `A [!=] B` | Compare whole matrices, returning one Boolean value |

In a batch product, the last two axes describe a matrix and the preceding axes describe a collection of matrices. The batch-axis sizes of both inputs must match.

For `A [\] B`, A must be square and nonsingular; for `A [/] B`, this requirement applies to B. Other problems explicitly select `leastSquares` or `pinv`.

The following methods belong to `math\linear`: for example, `inv(A)` means `math\linear\inv(A)` when that name is in scope.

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

This lists all 8 square operations and 24 `math\linear` methods. Here `rank` means matrix rank, not the number of Array axes. `norm` defaults to Frobenius and `cond` to `order := 2`; `slogdet` returns `sign` and `logAbsDet`. Matrix `exp`, `log`, `sqrt`, `sin` and `cos` act on the whole matrix.

To solve again using existing factors, select a result profile that defines `factors\solve(...)`. Result layouts, supported dimensions, numerical options and failures are specified in the [complete matrix contracts](../docs/spec/TENSOR_EXPRESSIONS.md#matrix-contracts).

<a id="matrix-depth-example"></a>
##### Example. Whole matrices, rows and elements

The same input matrices produce different results depending on the operation and depth:

```lmx
FlatDepth:
    return: @
    run:
        throws: copy(@`[*]`\throws) copy(@`*`\throws)
        [2][2]int: a [1 2 3 4]
        [2][2]int: b [5 6 7 8]
        return: (a [*] b, a .(1)[*] b, a * b)
```

`FlatDepth\run()` returns a group of three results. The table lists each result's elements in row order:

| Expression | Shape | Elements |
| --- | --- | --- |
| `a [*] b` | 2 × 2 | `[19 22 43 50]` |
| `a .(1)[*] b` | 2 | `[17 53]` |
| `a * b` | 2 × 2 | `[5 12 21 32]` |

In the first case, for example, element 19 is `1 * 5 + 2 * 7`. At `depth = 1`, the method receives pairs of rows: the first gives `1 * 5 + 2 * 6 = 17`. Ordinary `*` multiplies elements at matching coordinates. [Source example](../docs/spec/examples/array_expressions/flat_depth.lm3).

<a id="matrix-power-example"></a>
##### Example. Integer matrix powers

`[**]` applies matrix multiplication to a square matrix. Power zero produces the identity matrix:

```lmx
MatrixPowerValues:
    return: @
    run:
        throws: copy(@`[**]`\throws)
        [2][2]int: a [2 1 0 3]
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

<a id="mathematics"></a>
### 6.5. Numeric operations and contexts

Numeric types and operations are selected through ordinary constructors, descriptions, and callable values. They include machine integers and floating-point types, `bigint`, `real`, and `decimal`; this is not a closed list of all possible language types. A backend library is an implementation choice, while the source contract defines range, precision, rounding, and conversion behavior.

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
A declaration introduces a name; a use does not. DATA declarations become visible in order at their lexical level. During execution, a CODE local becomes visible when its declaring method is reached, including a const local. It remains available in its ordinary nested control blocks. Preparation does not expose a future CODE local or run its initializer early.

Two distinct declarations of the same variable at one lexical level are an error when preparing a call's DATA or compiling or executing its CODE. A nested declaration can shadow an outer declaration, and running one original declaration again is ordinary repeated execution. The pure graph may retain any repeated Structures and literals, including named fields of different kinds. `S\[index]field` selects an occurrence, where index is any expression returning `size_t`.

A method described earlier in DATA can use a later sibling after that DATA has been completed before the method's execution. This does not permit an earlier direct DATA atom to refer forward to a declaration not yet visible, nor make a future CODE local available before its declaration is reached.

<a id="reference-atoms"></a>
A direct reference atom can resolve backward and upward through the visible lexical tree, including self and ancestors. An explicit path starting from an already available object can reach a later field of that object; the path's first segment must already be available. An unresolved word does not retroactively become a reference because a matching declaration later appears.

<a id="method-parts"></a>
### 7.2. One executable Structure and its DATA

A **callable** is an ordinary Structure selected for execution. The call executes the selected C's own body as CODE. Its actual `parent(C)` supplies DATA: input places, their requirements and defaults, and any result description. A bare name and an explicit path to the same C use the same DATA, as shown in [DATA traversal](#data-root-declaration-execution).

A named positional signature is a separate requirement. It describes the contract a callable reference must meet; it creates no implementation and cannot replace the selected callable's actual DATA.

Call preparation reads root DATA declarations through the common namespace and explicit field-stream contracts. Computed initializers execute on demand. CODE locals belong to the activation; the source graph is retained, and another call uses its own locals. The selected occurrence retains its identity, physical parent and lexical context node regardless of its access path or a shared native function address.

A pointer variable calls its stored target. Two pointers holding the same C address use the same parent, however their values were obtained. Copy retains that original target and parent. Merge constructs copied graph records with corresponding parent links through its common map. Collecting a method pointer into another container does not itself reparent the method.

<a id="graph-data-and-call-validation"></a>
#### 7.2.1. Stored fields and the DATA of a call

The same stored Structure can be read as graph data or used to prepare a call. These operations have different requirements. Consider this graph fragment:

```lmx
Model:
    int: x 5
    int: x 8
    return: int
    read:
        return: x
```

| Operation | Result |
| --- | --- |
| `Model\[1]x` | Read 8 from the second field named x. |
| `Model\read()` | Reject compilation of the call: preparing its DATA finds two distinct input declarations of x at one lexical level. |
| `Model\read(x := 5)` | The same error: supplying an argument does not remove the duplicate DATA declarations. |

Both fields remain valid data in the pure graph. The direct path selects one occurrence without preparing a call frame. Calling read instead uses Model as DATA, so its variable declarations are checked before arguments are bound or the body runs. The same rule applies when a call is prepared at runtime. Another method that does not use Model can compile while these records remain in the graph.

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

call has two parameter names: code selects the executable target, and args supplies its actual arguments. The corresponding named forms are `call(code := @C)` and `call(args := @A; code := @C)`. Input declarations still come from C's actual parent; args supplies only the material used to fill them. Named elements of that material are matched to the target's inputs in the ordinary way.

Every call selects one target, prepares or reuses its DATA, passes arguments and creates separate CODE-local state. Type checks follow the [execution-mode rules](#admission). Calls to `test`, converters and explicit `catch` handlers use the same mechanism.

The following example combines two DATA definitions with three subsequent CODE calls:

```lmx
Counter:
    int: steps 0

Step:
    int: x 5
    add:
        Counter\steps := Counter\steps + x

Step\add()
Step\add(x := 2)
call(@Step\add)
```

These three independent calls leave Counter's steps equal to 12: they use 5, 2 and 5. Between these calls the preceding Step DATA activation has ended, so the later call starts from its ordinary source. `Step()` would execute Step itself. It would not select add automatically.

A whole-value read of a callable invokes nothing. An explicit path reads the selected field, including the record of a computed declaration, without executing it. A bare input x in an active call reads the selected logical place; `D\x` addresses the original graph. Equal initial values do not make those the same place.

<a id="data-root-declaration-execution"></a>
#### 7.2.3. Declarations under modifiers and explicit paths

DATA traversal discovers declarations at their lexical level. A modifier such as `const`, `dynamic`, `required`, `immutable` or `independent` preserves the root declaration meaning of the item it modifies, while its own written node remains in the graph. This visibility does not change the declared Structure's actual parent or the DATA of its calls.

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

A pointer call to that Inner and `call(@D\const\Inner)` use the same actual parent and cannot supply a result either. The failure occurs before Inner's body runs. Obtaining or storing its address never changes its parent.

Without const, Inner is a direct child of D. Its DATA then contains `return: int`, so `D\Call()` can obtain 7 from `Inner()`. The declared name is permanently bound in the frame in both versions. Frame modifiers do not apply to direct graph access through `\`. [The guide](LMX_semantics_guide.en.md#data-name-and-explicit-path) shows both complete forms.

Preparing declarations does not run all stored operations. `import`, `copy` and `merge` use their source-argument contracts when reached by the consuming operation. An explicit source call is then evaluated when needed; inspecting a path, preparing a namespace or reading a signature does not execute it early.

### 7.3. State used by a call

Each call has separate CODE-local state. DATA places can remain active while several calls use their owner. A call reuses an active DATA frame for its actual parent; an explicit actual updates that place, and omission keeps an already established value. Otherwise a new DATA frame is prepared from ordinary sources. [Retained DATA](#retained-data-frame) gives the detailed lifetime, recursion and binding rules.

A signature describes input requirements; it does not execute their declarations as a body. `int: x compute()` contributes the int requirement, with a retained default, but reading the signature does not run compute. A nonprimitive formal uses a reference requirement such as `@Model: p` and ordinary admission; transport itself performs neither an implicit merge nor C aggregate copying.

<a id="removed-builtins"></a>
Call forms express these relationships directly: data is an ordinary user name, node denotes the executing method’s lexical environment, and call accepts a target and optional actual material. A callable is defined by an ordinary Structure, while `::` declares a named contract for its type.

<a id="fn-signature"></a>
### 7.4. Named positional signatures

A **signature** describes the arguments a callable accepts and the result it returns. It records the number, order and complete type requirements of its inputs. The `return` field specifies the result requirement; without it, the signature describes a procedure—a call with no returned value.

The operator `Name :: description` declares a constant name for a signature. The left side supplies the new name, in the NAME role. The right side supplies one description, read as data in the DATA role. A signature is **named** because the description can be referred to by name, and **positional** because inputs are matched in order: first to first, second to second.

In the following three examples, the description is written directly to the right of `::`. Parentheses collect its declarations into one group, and semicolons close the short forms of those declarations:

<a id="signature-description-consumption"></a>
```lmx
SumSignature :: (int: a; int: b; return: int)
SameSignature :: (int: first 7; int: second computeDefault(); return: int)
WithHelper :: (int: x computeDefault(); Helper(int: internal 3), return: int)
```

SumSignature and SameSignature have the same signature type: two int inputs and an int result. The names a, b and first, second may differ, as may the written defaults. Matching depends on the type requirements and their order. All parts of an Array, pointer or qualified type requirement are preserved.

Reading a description extracts requirements from its declarations. For example, `int: x computeDefault()` describes one int input, while the computeDefault call remains unexecuted in the source description. WithHelper also has one int input and an int result: Helper is a nested Structure definition, so its internal field does not become an input of this signature.

**Fourth example: a description in a separate Structure.** This is another way to write the first example:

```lmx
SumData:
    int: a
    int: b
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
    int: a
    int: b
    return: int
    sum:
        return: a + b

@SumSignature: sumPtr @SumContext\sum
```

`sumPtr(a := 2; b := 3)` calls SumContext\sum and yields 5. SumSignature describes its input and result requirements; execution uses the body of the method that sumPtr points to. Defaults, argument requiredness, dynamic rules and declared failures also belong to that method. Using the signature preserves its ordinary execution behavior.

<a id="fn-satisfies"></a>
### 7.5. Matching a signature and using its labels

To check a callable Structure C against a signature, `satisfies` reads its input and result declarations from the actual `parent(C)`. It then compares input count and order, their type requirements, and the presence and type of the result. An optional or defaulted input still occupies its position. The comparison includes complete LMX requirements, such as reference targets, Array elements and result structure, rather than only machine-value size or a type tag.

Names, initializer values and body trees are not signature match criteria. Positions are not rearranged by names. The fact that a particular call could convert actual values does not permit skipping or permuting declared signature positions. Hidden native arguments, external names and CODE locals are not additional explicit inputs.

A `dynamic: x` declaration in DATA occupies an ordinary input position even though its type is computed. Signature checking and inspection, as well as partial-call construction through partial, retain the declaration and its type-computation context. Once the actual type is obtained, it determines the position's requirement; until then, ordinary selection and demand rules apply. Dynamic permission determines where the value may come from, but does not itself change callable type identity.

A structural model specifies field names and types. With a Consumer, `satisfies` checks the fields that Consumer uses; without one, the model supplies the requirements. A `return` field or a name ending in Signature does not turn a model into a positional signature. For example, an input-and-result model can be written as follows:

```lmx
PrioritiesTemplate:
    []char: name
    return: int

Priorities:
    []char: name
    return: int
    lookup:
        return: sys\priority(name)

PrioritySignature :: @PrioritiesTemplate
@PrioritiesTemplate: priorities_data @Priorities
@PrioritySignature: priority_fn @Priorities\lookup
```

The structural template requires no lookup field. When checking the full Priorities with a Consumer, the fields used by that Consumer are checked. PrioritySignature compares the callable's ordered input and result types; its inputs belong to its parent, not to fields physically inside lookup. A merge composition preserves the copied method's corresponding parent through its shared map without executing lookup when reading the source.

<a id="fn-public-labels"></a>
#### 7.5.1. Public labels map to positions

A **public label** is an input name in the signature description. In a call through a pointer constrained by that signature, the label first selects a signature position and then the implementation's input at the same position. The implementation's input names may therefore differ. A direct call uses those implementation names; a call through the signature does not treat them as fallback names for its public labels.

```lmx
SelectSignature :: (int: count; []char: text; return: int)

First:
    int: n
    []char: s
    return: int
    select:
        return: n

@SelectSignature: chosen @First\select
```

`chosen(text := "x"; count := 3)` maps text to First's second input s and count to its first input n, yielding 3. The actual expressions still run in written order. Direct `First\select(s := "x"; n := 3)` uses the implementation labels. The public call cannot use n unless that label is also declared by its signature.

A candidate whose first input is `[]char` and second is `int` cannot satisfy the signature above: it requires `int` first, then `[]char`. The labels text and count do not change that order. When both types are int, different or swapped labels do not prevent a match and do not rearrange supply: public positions 1 and 2 still reach candidate positions 1 and 2.

Signature matching transfers no defaults, requiredness, throws or execution policy from the template. A template default 1 does not replace a candidate default 2. A compatible candidate can still reject an omitted required input; hidden autofill does not rescue that selection. After explicit supply, implicit binding uses the candidate's real names and policies, not the signature labels. A positive match neither equates algorithms nor proves every future actual set admissible.

<a id="fn-forms-equivalent"></a>
#### 7.5.2. Describing the same signature in two forms

A DATA description and a type-token description produce the same kind of signature value. That signature can be stored, passed, returned, checked with `satisfies`, inspected and used to construct adapters. Moving between these description forms requires no signature conversion.

Compatibility compares input count, order, full input requirements, result presence, and full result requirement. Formal labels, defaults, requiredness, throws, and body do not become signature identity. Names inside a structural input model still belong to that model's requirement.

Public parameter labels map named actuals to positions. A target with different labels can match positionally; synthetic p0-style labels are presentation only. Describing either signature does not execute it. A signature match supplies no template defaults to the actual candidate.

<a id="signature-arrow"></a>
The canonical type-token constructor is `->`. Its operand form takes one left TYPE and one right occurrence. `A0 -> (A1 R)` reads the left type followed by that group's types: inputs A0, A1, then result R. `A -> R` has one input. `A -> (B -> C)` has one A input and a callable result B→C; that nested signature stays one TYPE.

The ordinary method projection takes one token sequence: `` `->`(tokens := (A0 A1 R)) ``. A nullary form is `` `->`(tokens := (R)) `` or `Nullary :: (return: R)`. The helper `` FxToTypes\`->`(inputs := inputTypes; result := resultType) `` accepts its separate input sequence and result under the same builder contract.

`Name :: DATA` declares a named signature. `signature(@C)` obtains a description of callable Structure C, passed whole by reference. `type(x)` or `x type` returns x's canonical TypeRef with all constraints of its Array type. Equal TypeRefs identify one canonical type; `satisfies` also accepts different compatible types.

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

Grouping selects written occurrences before execution. The selected constructor consumes its one group according to its TYPE-list contract, not by generally stripping argument boundaries. Complete nested models, pointers, fixed Array sizes, ordered axes, and nested signatures retain their full requirements. A formal input with requirement T contributes that requirement even without an initialized value; no absent value bytes need to be read. The result is a canonical signature TypeRef. Canonical void means no result. The universal pointer type `@`, absence of a pointer value, an initialized null pointer, and void have distinct meanings.

<a id="named-actuals"></a>
### 7.6. Resolve the target, then supply its arguments

<a id="declaration-selection"></a>
A call first finds its explicitly named or referenced target through ordinary visibility rules. If the name is repeated, it needs an occurrence index such as `S\[1]func()`; the index may be an expression returning `size_t`. Argument types and argument count (arity) do not choose among same-named targets. Native variants belong to the target already found and determine how its call executes.

The selected target's DATA declarations establish the known order of its variable places. The applicable active frame is reused or a new one prepared. Ordinary nested Structure definitions are not inputs. The call then processes one actual sequence and fills those already determined places.

A standalone actual `a := value` selects formal a. Through a constrained pointer this is a public signature label; directly it is the candidate's own label. `f(a := a(5))` explicitly calls the inner a once and supplies its result to the outer a input. By contrast, `a(5)` or `a: 5` as an actual is an ordinary positional call result, not named supply merely because its head matches a formal.

The positional counter follows one rule:

- An unnamed actual fills the next position while the counter is active.
- Naming the current position also fills it and advances the counter.
- Naming another position disables subsequent positional supply; the counter never restarts.

Unknown explicit names, duplicate supply and excess actuals are errors. For inputs a then b, `f(a := 1; b := 2)` fits the ordinary order, while `f(b := 2; 1)` does not.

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
| `f(@S)` | One pointer to the whole Structure S |
| `f(S)` for nonoperator lmx S | S's contents grouped within their own region and passed to one input under its contract |
| `f(arg := @S)` | S supplied whole to the selected named input |

Naming an actual selects its receiving place without changing the right-hand grouping. Once the target has been selected, the call maps the grouping results to receiving places. An empty or multi-field group remains one argument; the receiving method reads its contents.

<a id="two-kinds-of-receivers"></a>
Argument roles belong to the resolved consumer. Ordinary callables and CODE methods use common sequence processing and each selected VALUE/PLACE/body contract. `::` and modifiers read DATA without executing formal initializers. Copy, merge and import use their explicit source contracts: respectively one, at least two and at least one source. Retained declarations and associated bodies preserve their written form and established context. Placement or the count of written groups creates no separate argument algorithm.

<a id="selection-examples"></a>
#### 7.6.2. Argument evaluation and defaults

Checks known before effects happen first. An unknown explicit formal in `f(x := touch())` is diagnosed without running touch. A future computed lmx is processed after its needed producer runs; already completed effects are not repeated to test another interpretation.

Demanded actual expressions run once in written order. Each value is received before the next; failure stops later actuals and prevents body entry. Necessary receiving places exist before expressions that use them. The selected mapping is retained throughout execution.

An argument that is supplied and admitted sets the input value, and that input's original initializer is skipped. Zero counts as a supplied value; explicit nil also differs from omission. An incompatible argument fails rather than being replaced with a default. A new place with no argument uses the selected implementation's own ready value or retained initializer. A computed initializer runs only on demand, not during graph construction or a general call-entry pass, and caller locals do not replace its value. An omitted source-graph initializer does not cancel an applicable active lexical place. A new own place with no such source may receive permitted dynamic filling; without an admitted source, it remains uninitialized. Reusing active DATA preserves its established values under [the retained-DATA rule](#retained-data-frame). Input requiredness is checked during call selection; a required reached in CODE checks initialization at that point of execution.

<a id="declaration-arguments"></a>
### 7.7. Passing a declaration for later execution

A place-declaration method supplied as an actual is **a DATA Structure**. The supplied value is the complete form, including its internal name and initializer. Passing it does not execute the initializer. This applies equally to `int: item expression` and `int(item expression)`. An ordinary `Producer()` actual remains a CODE call, and an anonymous Structure is passed under its actual receiving contract rather than called merely because it is a Structure.

The ordinary outer positional/name mapping selects the receiving variable. The declaration's internal name is never searched for in the callee's inputs.

| Actual | Selected input | Preserved value |
| --- | --- | --- |
| `int: item producer()` | Next positional input | The complete declaration Structure |
| `step := int: item producer()` | The outer label step | The same complete form, still declaring item |
| `step := @S` | The same outer label step | The whole pointer under step's requirement |

For reference inputs a and then b, `g(int: b producer())` supplies the declaration to a. Its internal name remains b, but producer has not run. To supply it to b, write `g(b := int: b producer())`. Renaming only the internal declaration changes the retained form, not the receiving position or positional counter. Through a signature-constrained reference, only the outer label uses the public-label map.

The formal keeps its requirement: `satisfies` checks the supplied declaration Structure against it. The initializer result does not replace that Structure, its internal type does not replace the formal's type, and the argument is not remapped to another position. For a target with no inputs, one declaration is an excess argument and is rejected without running its initializer. An applicable conversion converts the supplied Structure rather than executing its stored initializer.

The method can later execute the retained declaration explicitly. Each reached execution repeats the initializer and establishes or updates the corresponding place. This is repeated execution of one written form. Two distinct same-level declarations of one variable are forbidden when preparing a call's DATA or compiling or executing its CODE; storing both records in the pure graph is allowed.

When the receiving method executes the supplied declaration, the declared place joins its root CODE namespace. This does not add a field to the source DATA or CODE. The associated body uses that same place and the live source places of the supplied context; entering the body neither repeats the initializer nor copies the place. The retained declaration remains separate from its latest computed value, and its physical parent remains the original argument Structure. Retaining the form does not extend a finished activation's lifetime.

The following example uses a retained declaration to obtain one item and a separate body to process it. `while` repeats the body, `throw: Stop` reports the producer's declared completion, and `catch` handles that exit so `break` can leave the loop. Their full control rules follow in [branches and failures](#branches). Here they show why receiving a declaration differs from executing it.

#### 7.7.1. An iterator expressed through those two arguments

```lmx
cycles:
    @: iteration
    @: body
    iterate:
        while: 1
            iteration()
            catch:
                Stop:
                    break
            ---
            body()

numbers:
    int: position 0
    return: int
    next:
        throws: Stop
        if: node\position >= 3
            throw: Stop()
        node\position += 1
        return: node\position
    demo:
        node\position := 0
        int: total 0
        cycles\iterate: int: item numbers\next()
            item *= 2
            total += item
        return: total
```

The call is `numbers\demo()`. Both next and demo take their result description from numbers. The explicit `node\position` accesses its persistent graph field, and demo resets it to zero. Cycles is declared before numbers refers to it.

The first argument of iterate is the whole `int: item numbers\next()` declaration, assigned by position to iteration. The second is the associated body, assigned to body. These input names do not select same-named parts inside the supplied Structures. `iteration()` explicitly calls next once and establishes or updates item. `body()` doubles that same item and directly changes the original live total from demo.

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
    iteration := int(item numbers\next());
    body := (
        item *= 2
        total += item
    )
)
```

The normal positional-counter rule still applies. A present empty body differs from an omitted body. A genuinely nested declaration of item can shadow the supplemented root place, and independent receiving executions do not share an item stored in the source graph.

<a id="declaration-observations"></a>
Executing the supplied declaration creates a local place; the associated body uses it under the receiving method's rules. The source declaration and its parent remain unchanged until an explicit graph write.

<a id="completion-semantics"></a>
### Source levels, return and end

The source parser builds nesting from indentation and explicit structural boundaries. A decrease through any number of established levels completes the intervening blocks and places the next field under the indicated parent. This is sufficient in both DATA and CODE; an explicit closing word or fence is optional. `return`, `end` and `until` remain ordinary written occurrences at their source levels.

In CODE, a return at the same body level as `if` and `else` is the next statement of the enclosing method. Both branches in the following valid body fragment reach the final return:

```lmx
@size_t: place reserve_query\find(arena; item)
if: place = 0
    \result := item.length
else:
    \result := \place
return: 0
```

A headed Structure in CODE is a call; Structure declarations belong to DATA. The following sibling return therefore acts in the enclosing callable. In DATA, a return field describes the result contract for methods using that DATA. To execute a return in a method, write it inside that method's CODE. The written context determines the role of each return occurrence.

The semantic handler interprets an optional `end: head` against the complete head, source position and applicable context. Stored data can retain end as an ordinary field, and a local Mix document uses the same source parser with the Mix handler's meaning for end.

[Parser and semantic boundary](LMX_grammar.en.md#parser-semantic-boundary) · [return and end](LMX_grammar.en.md#close). A fence of 3–80 dashes, blank physical lines, paired delimiters and protected literals retain their structural roles.

<a id="return-in-data"></a>
## 8. Results and return

DATA describes the result type, and CODE obtains its value. Reading the description executes nothing. A reached `return: value` evaluates the value, follows the [type-checking rules](#admission), and ends the call.

### 8.1. The result belongs to DATA's contract

`return: int` in DATA describes the requirement for an int result. Each activation obtains its own result when `return: value` executes in CODE. Bare return exits without a value; ordinary completion of the body likewise leaves the call without a return value.

To use a call's result, the receiving operation first reads its description in the callable's actual DATA. An arbitrary return field written inside the body does not replace that description. Closing a Structure does not itself return a value either. For example, `square := x * x` inside square is not a return: square names a Structure, not a writable result cell. A value is returned with `return: value`.

<a id="structure-result"></a>
DATA can describe a structural result in a nested return block, for example one with int fields x, y and z. This is a description rather than shared result storage. Constructing the returned value belongs to evaluation of the return expression; transfer itself preserves exact reference identity.

After acquisition, the actual result type and receiving operation determine processing. A computed lmx used as a value follows the [common grouping rule](#expression-structural-grouping), including the simplification of single-element wrappers. Group assignment can consume that value's elements under its assignment contract without an implicit copy or a special sole-argument rule.

Returning from C ends that invocation, not automatically its whole actor or active outer DATA owners. Cleanup and exit ordering follow [the exit rules](#exits).

<a id="callable-observations"></a>
The same contracts apply across native-to-native, native-to-interpreter, interpreter-to-native and interpreter-to-interpreter calls. Agreement concerns the actual value, its type and the place changed by a write. A matching numerical result alone would not make a copied local equivalent to a shared DATA or transparent caller place.

<a id="early-return-example"></a>
#### Example. `return` inside a branch

The method increments a counter and returns a value from the selected branch:

```lmx
stream:
    int: reads 0
    return: int
    next:
        node\reads += 1
        if: node\reads <= 3
            return: node\reads * 5
        return: -1
```

Four successive calls to `stream\next()` from the initial state shown return `5`, `10`, `15`, `-1`. In the first three calls, `return` inside `if` ends the entire `next` call. In the fourth, the condition is false and the final `return: -1` executes. Each return preserves the counter increment; after four calls, `stream\reads = 4`. The [loop-reading example](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#op12--a-while-condition-repeats-evaluation-not-a-cached-first-result) uses this method.

<a id="admission"></a>
## 9. Type checking and qualifiers

**Consumer** is the expression using the supplied value. `satisfies` checks the used fields at every nesting level explicitly accessed by Consumer and primitive compatibility under the actor’s conversion table. A child actor inherits that table. `satisfies` then runs the specified `test`, the analytical part of typing.

The `satisfies` result is cached, including checks made during compilation. [§9.3](#qualification) covers the modifiers `const`, `immutable` and `independent`.

### 9.1. What `satisfies` checks

If Consumer reads only `x`, the check requires `x` and a compatible type. An access to `x\y` checks `x` and the used nested field `y`. A successful `satisfies` preserves the value's actual type.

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

`candidate` is the value being checked. `requirement` describes what the receiving place requires: in the declaration `@A: p`, `A` supplies that description. `Consumer` is the expression that uses the supplied value.

A structural model specifies field names and types. Consumer determines which of those fields its accesses require. The candidate supplies their actual values and memory locations. Field order may differ between the model and the candidate.

<a id="satisfies-structural-model-example"></a>
##### Example T01. Model and candidate fields

`CoordinateModel` describes fields `x` and `y` of type `int`. `Scrambled` has those fields in a different order and an additional field, `extra`:

```lmx
CoordinateModel:
    int: x
    int: y

Scrambled:
    int: y 7
    int: extra 91
    int: x 4

CoordinateProbe:
    return: int
    run:
        # view refers to Scrambled under the CoordinateModel requirement.
        @CoordinateModel: view @Scrambled
        # x = 4, y = 7, so before = 47.
        int: before view\x * 10 + view\y
        # Change x in Scrambled.
        view\x := 9
        return: before * 100 + view\x * 10 + view\y
```

The three roles in this example are:

| Argument | Corresponding part of the example |
| --- | --- |
| `candidate` | `Scrambled`, the actual Structure whose address is passed to `view` |
| `requirement` | `CoordinateModel`, the model in the declaration `@CoordinateModel: view` |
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

The full source example and its verification conditions are given in [T01](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#t01--a-models-physical-field-order-need-not-match-the-candidates).

##### Which requirements are checked

If Consumer reads only `view\x`, the used field `x` is checked against the model's requirement. For a model with a nested field `position\x`, an access to `p\position\x` requires corresponding fields `position` and `x` in the candidate. The check thus covers the used fields at every nesting level explicitly accessed by Consumer. Primitive compatibility follows the actor's conversion table. For a callable field, the check covers the arguments, names, defaults, result and declared failures of that particular call.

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
| L2 and L3 interpretation | Perform the full checks, using cached results. |
| Compiled L3 | Retain the full operation checks, using cached results. |
| Explicit `satisfies` | Check the stated requirement and return 1 or 0. |

For AOT, the `test` phase follows L1/C generation and precedes machine compilation. It starts in the interpreter; nested calls choose native execution or interpretation normally. A required `test` returning 0 stops the build.

For `dynamic: x` without a written type, the interpreter and L3 use checked `sys` methods; compiled L2 calls their machine core without automatic `satisfies`. DATA comes from the selected method's parent. A named signature maps public argument names to positions.

<a id="graph-tests"></a>
<a id="test-receiver-contract"></a>
#### 9.1.5. Analytical checking: `test`

`test` checks a condition stated by the program. For example:

```lmx
test: op @checkIncrement
```

Here `op` is associated with the checking Structure `checkIncrement`. After checking used fields, `satisfies` passes the candidate to that Structure. An entire Structure is passed by the pointer `@link`; the checking method receives an ordinary argument under its contract.

`test` belongs to Consumer, or to `requirement` when Consumer is omitted. Multiple tests run in order. The first 0 stops the check; success requires every test to return 1. Expected failures use `catch`; an uncaught failure does not become a successful check. The checking method must also have access to the fields it uses.

A stored `test:` form remains data. It runs for the corresponding `satisfies` check or in the build-test phase. A nested Consumer owns its own tests; reading the graph does not run them. The association and test body remain in the graph for copying, serialization and editing.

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

Writing an explicit path changes the shared target. Pointer assignment changes the pointer; Array assignment copies elements into existing storage. Retained DATA is shared by the calls using it; a CODE local belongs to its activation. A name bound to a caller place writes that place directly.

<a id="admission-case-6"></a>
#### 9.2.6. Obtain independent data

An Array formal receives copied elements; a pointer formal retains a shared target, an alias. `copy` copies addresses; `merge` deep-copies the graph while preserving internal relationships. `immutable` prevents changes to the value.

<a id="admission-case-7"></a>
#### 9.2.7. Prepare call arguments

Every used external name needs a source. `dynamic` permits lookup in the caller; `required` demands explicit input supply on every call. An omitted primitive argument with no value remains uninitialized, while an Array has a constructed descriptor. Types and used fields are checked through `satisfies` under the execution mode's rules.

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

`sys\resize` preserves the descriptor address and moves storage when necessary. An L3 element reference stores the descriptor and index; a raw address into the old storage is not updated automatically.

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

Modifiers apply when the corresponding form executes. Parsing and graph inspection retain the form as data. The compiler checks its use in compiled CODE.

#### 9.3.1. `const`

`const` protects a binding in a frame or namespace. A declared Structure name has a constant binding without `const`. A direct `\` path accesses the graph, following the selected slot's write rules.

For a pointer, `const` prevents pointer replacement; `immutable` protects its target. `const: immutable` combines both protections. The modifier remains in the graph, for example on the path `D\const\Inner`.

#### 9.3.2. `immutable`

`immutable` applies to a primitive, a selected Structure tree, or an Array with its descriptor and elements. Protection covers the whole constructed value, including its type description. All references preserve its identity; qualification does not create a copy. An immutable external-resource descriptor does not prevent changes to the external resource itself.

A new value receives its immutable TypeRef before publication, when it becomes accessible to the rest of the program. Each base type has its own immutable type description. An existing immutable value is retained; `immutable: Existing` rejects an existing mutable Structure.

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

The interpreter and L3 reject an immutable write before changing the value. Compiled L2 adds no automatic check; such a write has undefined behavior if the compiler did not reject it.

#### 9.3.3. `independent`

`independent` constructs a root with parent = 0, retaining its fields and internal links. It does not change an existing object's parent.

A method inside an independent Structure accesses its fields through internal links and uses explicit references, permitted `dynamic` inputs and Messages. External names reached only through the removed parent link are unavailable. A supplied Array retains its dimensions and ordinary transfer rules.

#### 9.3.4. Combining modifiers

A modifier receives a value or declaration. Its position and grouping determine the argument: a declaration tail, returned expression or `merge` argument follows the corresponding method's contract.

With several arguments, the modifier applies to each in order. `const(int: a 1; int: b 2)` processes two declarations. `const: (int: a 1; int: b 2)` supplies one anonymous Structure as DATA. The same rule applies to `dynamic` and `required`.

The result's TypeRef describes its qualified type. `independent` also changes the new root's parent. The [eternal](#eternal) section describes lifetimes with these modifiers.

<a id="branches"></a>
## 10. Branches, loops and failures

Control methods select branches, repeat bodies and leave execution regions. Their graph records remain data; they act when executed as CODE.

Calls execute within a Message. A **turn** is one scheduled unit of its execution. Returning from a call does not itself end the turn; the [Message model](#messages) defines that boundary.

### 10.1. Branches and loops

A control method decides which parts of its argument Structure to execute and when. In DATA, a written `if`, `for`, or similar form is a stored Structure. A path such as `D\if` reads that record; execution occurs when a consumer uses it as CODE.

| Method | Order of work |
| --- | --- |
| `if` | Evaluate the condition once; execute the body when true. |
| `else` | Belongs to the immediately preceding sibling `if` and executes when its condition was false. An intervening statement breaks the pair. |
| `match` | Select a branch under the expressed pattern contract. Admitted pair/group forms, `default`, union, and coverage follow the selected pattern family. There is no implicit fallthrough. |
| `while` | Check before each iteration; the body may execute zero times. |
| A body closed by `until` | Execute the body, then repeat while the postcondition is false. It executes at least once. |
| `for` | Initialize once; then repeat condition, body, and step in that order. |
| `each` | Consume container elements or an explicitly selected iterator. |

Range shorthands and other control families keep their own explicit contracts. An anonymous `until` body runs in the current activation. A named Structure with an `until` postcondition describes a callable whose body is that loop: construction in DATA stores it; an ordinary call executes it. The same headed form in CODE calls its head and supplies actual arguments under the common call rules.

An iterator produces an element with `yield` and completes through declared `throw: Stop`. `None` may be a genuine element. Other declared failures propagate normally. A reference such as `words` and an explicit empty call `words()` have different roles.

| Transfer | `while` | `until` | `for` | `each` |
| --- | --- | --- | --- | --- |
| `continue` | Check the condition. | Check the postcondition. | Perform the step. | Obtain the next element. |
| `redo` | Repeat the body without checking. | Repeat the body without checking. | Repeat the body without a step. | Repeat with the same element, without `next`. |
| `break` | Exit. | Exit. | Exit. | Exit. |

An unlabelled transfer chooses the nearest suitable active loop. A label identifies a transfer target; for `continue`, that target must be a loop. `redo` repeats the active loop body without progress and can therefore repeat forever. Each abandoned scope performs its registered cleanups. The corresponding control operation determines the permitted targets of other transfers.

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
        throws: copy(@Unselected\fail\throws)
        return: 1 ? 42 : Unselected\fail()
```

`LazyConditional\run()` returns **42**: condition 1 selects the left branch. `Unselected\fail` is in the right branch, so its body does not execute. Changing the condition to 0 would call `fail()` and propagate its declared `NotChosen` failure to the caller. [Source example](../docs/spec/examples/expression_slices/003_lazy_conditional.lm3).

<a id="exits"></a>
### 10.2. Leaving a scope and running cleanup

`finally` registers an action in the current scope. Registration stores the action; leaving the scope runs registered actions in reverse order. Cleanup applies to ordinary completion, `return`, `throw`, loop transfers, `redo`, `retry`, diagnostic termination, stopping, and cancellation.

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

Qualify a list that would otherwise collide with the receiving name: `throws: copy(@Steps\throws)`. Sharing a list neither inherits a handler nor removes the caller's obligations. A failure handled on every relevant path need not propagate outward; a rethrow or an uncovered path does.

Every selected operation exposes its finite list of recoverable failures at `target\throws`, including operators and system methods. For example, `throws: copy(@sys\resize\throws)` uses the actual resize operation’s failure list without calling it. If the program explicitly chooses among several operations, its failure description uses the selected target or the union of all reachable targets’ lists. An adapter’s own failures also belong to its public contract. Translation diagnostics remain outside the recoverable-failure list.

#### 10.3.2. Throwing and handling

In `throw: Name(arguments)`, arguments are the data accompanying the failure, or its **payload**. They are evaluated before the current activation is exited under the cleanup rules. The call does not return its ordinary result. The selected catch container receives the payload in its DATA with the same argument mapping and checks used by an ordinary call.

A `catch` establishes a landing point in the caller's block. Its named handler bodies are skipped on the initial straight-line pass. A delivered failure selects only the corresponding body; normal completion then continues after the entire catch container.

This placement explains two useful arrangements:

- A handler before a call continues into the following region, so that call can be reached again as a new activation.
- A handler after a call continues beyond itself.

The region extends to the next `catch` at the same block level or to the block's end. A block's handler covers calls in its nested statement bodies, such as `if`, loops, and anonymous blocks; it may be written after the call. Sibling blocks retain their own landing points. Two same-named handlers cannot compete at one block level, even in separate catch containers, while separate nested blocks may each have that name.

During failure delivery, throwing the same name again from the selected handler proceeds to the enclosing calling context instead of re-entering that handler. An explicitly called handler follows the normal failure rules of its own call. Unhandled declared failures propagate through matching `throws` contracts.

Some language operations expose **implicit failures** whose lists need not be written by the programmer. They use the same named handler mechanism, but catching them is optional. An unhandled implicit failure reaches the executing Message's root and stops that object's execution (`running = 0`).

<a id="admission-failure-name"></a>
When the interpreter detects an operation error in a correctly constructed graph, it uses the implicit failure name `interpreter`. This includes a type incompatibility found by automatic `satisfies` at a reached call. An explicitly called method, `test` or converter retains its own declared failure name and data.

Grammar errors, malformed graphs and violated kernel invariants have their own diagnostics. A statically known incompatibility in a call's data is diagnosed when that call is compiled. Program `catch` does not intercept these diagnostics. Compiled L2 does not call `satisfies` automatically; explicit program calls remain available.

<a id="catch-common-model"></a>
#### 10.3.3. Shared DATA and ordinary calls to handlers

A catch container is ordinary DATA for its named CODE children. Declare shared inputs once directly inside it; `return` there can describe a result. Each handler body is a child Structure, and no separate parameter tuple follows the container or handler name.

Payload delivery and an explicit call use the same argument, default, omission, admission, dynamic-binding, and retained-DATA mechanisms. A shared declaration is not automatically required by every handler: `required` and actual use determine the obligation. Grouping handlers does not itself fill missing inputs.

If `C` contains the intended catch, `C\catch\Name(args)` explicitly calls its named CODE. It gets ordinary CODE locals and the actual parent's DATA, then returns to its call site. A handler can call another handler this way. Repeated container names use ordinary indexed occurrence selection. Placing a catch inside outer CODE does not capture that CODE's local frame as a lexical environment.

Failure delivery is different at the control boundary: it enters the selected handler point without adding an ordinary call activation, preserving the surrounding `return`, `break`, and `continue` targets. Its continuation is after the whole catch. Both forms use common binding and execution while retaining their proper control boundary.

```lmx
GreetingFailures:
    RetryGreeting
    SkipGreeting

Greeting:
    int: value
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
        int: first 0
        int: second 0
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
            int: badValue
            SkipGreeting:
                int: observed badValue
```

Each zero-valued call reaches its block's RetryGreeting handler. That handler changes the relevant local and continues to the following call, which starts again with its new actual. A negative value delivers an int payload to the outer `badValue` and continues after that outer handler. The two RetryGreeting handlers have distinct scopes and do not compete.

Adjacent catch containers can be combined only while preserving handler scope, shared DATA meaning, payload mapping, and continuation. Crossing an executable statement or a block boundary can change those properties. A handler without payload can share DATA with another handler when it neither requires nor reads an uninitialized shared field.

#### 10.3.4. Diagnostic termination

`sys\assert` checks an invariant. A false condition produces `AssertionViolation`, which is diagnostic rather than a recoverable `throw`. Ordinary catch cannot handle it, and it is not added to `throws`.

In the actor profile, diagnostic termination first follows the activation's cleanup rules, then delivers the diagnostic to the executing Message's diagnostic root. That Message receives no further turns. This does not make the failed turn successful or publish its pending outgoing Messages. The OS worker need not terminate, and stopping execution is distinct from destroying the object.

`log` and `error` record observations under their selected contracts. `error` alone does not imply a throw, assertion, return, or termination. Non-literal arguments are ordinary values: an unknown name is not automatically converted into a log string.

<a id="suspension"></a>
### 10.4. Restarting and suspending work

`retryable` defines a restartable region. Unlabelled `retry` restarts the nearest active such region; `retry: label` selects a named one. Cleanups for abandoned scopes run first. The transfer preserves the current activation's working values and does not undo graph edits, external effects, or published Messages. A transactional rollback needs an explicit data protocol.

`retry` itself creates no new call and restores no hidden environment. If repeated execution reaches a call or exit, that boundary follows its ordinary rules. A caught payload remains the handler's explicit input.

`yield` returns a produced value while suspending its activation. The activation retains its inputs, namespace, and working values for resumption. They are neither published into the graph nor reloaded from source on resumption.

Producer inputs are fixed when that activation begins. A later caller of `next` does not replace them with its own dynamic context. A separately called next-wrapper has its own inputs unless an explicit operation modifies the producer's saved state.

<a id="lmx-link"></a>
## 11. Addresses, links and pointers

A value and the place holding it are different objects of an operation. Reading a place obtains its value; taking its address identifies that place under the selected type and execution-level rules. A reference to a Structure also differs from a reference to the cell that stores that reference.

The lmx link has one deliberate address rule: `@link` returns the ordinary pointer to its target Structure. For an ordinary pointer variable p, `@p` still addresses p's own selected cell. The following rules keep these cases distinct.

### 11.1. The `lmx` link

The type `lmx` is a link to the Array that represents an LMX Structure. It is distinct both from that Array and from an ordinary pointer type. In its `{type value}` record, `type` refers to the `lmx` description and `value` contains the target address. Copying an admitted link copies that address and preserves the target's parent. It creates neither another target header nor an extra level of indirection. `lmx: x @S` is checked link initialization, not a general cast from any address.

The distinction matters when passing a structure to an expression:

| Form | Meaning |
| --- | --- |
| Bare `link`, or an expression returning `lmx` | An operator follows its template; the linked Array's contents are grouped within their own region, with the ordinary simplification of single-element Expression wrappers. |
| `@link` | An ordinary pointer to the target Structure, with the same address bits but a different type and translation. It passes the target whole. |
| `@p`, where `p` is an ordinary pointer variable | The address of `p`'s selected pointer cell. |

Thus `@link` addresses the target rather than the link cell and is not a pointer to a pointer. To rebind an ordinary pointer to the link's target, write `p := @link`. Bare `p := link` groups the RHS value and applies the selected assignment contract.

A bare visible Structure name denotes an `lmx` link; obtaining it does not invoke the Structure. In DATA, `S: Other` retains the reference to `Other` with its original parent. A whole-object consumer can follow it according to its own contract. Named and anonymous groups are LMX Arrays. During evaluation, the grouper removes single-element Expression wrappers while retaining an empty or multi-field group as one occurrence. Adjacent expressions do not join, and the link's target and source graph stay unchanged.

Pointer depth counts successive pointer levels; Array rank counts its axes. A pointer to a pointer has depth two. A matrix has rank two whether it is accessed directly or through a pointer. These counts describe different relationships.

### 11.2. Arrays and pointers

Arrays store elements of their declared type directly. `[]int` stores integers, `[]@` raw void-pointer addresses, and `[]lmx` link values. For untyped `[]`, the implied element size is `sizeof(unsigned char)`, one C byte: arbitrary flat data can be copied into it bytewise. A `[]@` element need not point to an arena record. Admission from `lmx` to `[]@` exposes the target Structure's storage contract; the reverse is not an implicit conversion. A checked `lmx` element must address an arena value.

Typed pointers to structural data support their target's operations: an Array pointer can be indexed and a callable pointer can be called. Assignment follows the separate [pointer-assignment rule](#pointer-assignment), including the actual type of its right side. Access through the pointer preserves the target's type and group or Array boundaries.

Pointer depth and Array rank are independent finite quantities with no language-wide fixed limit. A graph path such as `S[i]\[j]\[k]` follows successive objects. It is different from the rectangular dimensions of one flat Array, such as `[][][]int`.

<a id="pointer-assignment"></a>
### 11.3. What assignment copies

An assignment first resolves its destination and obtains the required right-hand side once. The receiving type, conversion table, and `satisfies` determine which operation is admitted.

| Destination and right-hand side | Effect |
| --- | --- |
| Ordinary pointer place and ordinary pointer value, including `@link` | Store the admitted address in the pointer place. |
| Ordinary pointer place and a number | Check the number as an address candidate for the receiving pointer type. |
| Pointer to Array and Array value | Copy elements into the target Array's existing storage. |
| Array place and Array value | Copy elements into its existing storage. Preserve its descriptor, parent, TypeRef, length, and storage pointer. |

For `@int: p`, the assignment `p := 16384` checks address 16384; it does not store the integer into the pointed-to cell. A failed address check does not change that interpretation. Address zero is admitted as null through the same mechanism, so `p := 0` needs no special assignment rule. To write the selected scalar target, use its explicit dereferenced place, for example `\p := 16384`.

Typed Array assignment checks types and exact shape/length and prepares the source snapshot before writing. Resizing is an explicit separate operation. Reusing an active DATA Array preserves its instance: a later Array actual copies into its storage, while a pointer formal transfers an alias. An omitted actual does not remove the existing descriptor.

The declaration `@: held (group)`, including `@: held ()`, creates a pointer to the written anonymous Structure. To redirect another pointer to a newly constructed group, first write `@: replacement (copy(@Source))`, then `p := replacement`. The second line has an ordinary pointer value on the right, so pointer assignment applies.

Executing an Array declaration creates an instance descriptor even without an initializer; primitive element values may remain uninitialized. Consuming an Array requirement as TYPE, including a pointer’s target type, obtains its shared immutable type description. Consuming a pointer-only declaration obtains that type description without constructing a target instance.

<a id="array-copy-reference-example"></a>
#### Example. Copying elements and passing a pointer

Assignment fills an existing Array. A pointer provides access to the original Array:

```lmx
ArrayCopyProbe:
    return: @
    run:
        throws: copy(@`:=`\throws) ReceiverIndex
        []int: destination [1 2 3]
        [3]int: source [8 13 21]
        destination := source
        @[]int: reference @source
        reference[0] := 99
        return: (destination[0] source[0] reference[0])
```

`ArrayCopyProbe\run()` returns the group **`(8 99 99)`**. After `destination := source`, both Arrays contain `[8 13 21]` in their own storage. Writing through `reference` changes the first element of `source` to 99; the first element of `destination` remains 8.

`destination` retains its `[]int` type, length 3 and original descriptor. `reference` points to the existing `source` of type `[3]int`. [Array assignment contract](../docs/spec/ARRAY_STORAGE.en.md#array-admission).

<a id="method-reference-assignment"></a>
### 11.4. References, copying and local places

`@: p @method` declares a pointer to the known method Structure without calling it. `p := @otherMethod` changes its target when the types are compatible; `p := 0` sets null. Another pointer holding the desired address is supplied by its value. Adding `@` to it instead takes the address of its own cell.

A stored callable pointer b is explicitly called by `b(args)`, `b: args` or `(\b)(args)`. Under ordinary precedence, `\b(args)` dereferences the call's result. Pointer levels are not removed to make an argument fit. A bare Structure reference and the address of a variable holding it remain different values.

A call's own declared input and CODE-local variables have logical places. `@x` addresses the same place that bare `x` reads or writes. For an ordinary own-place binding, updating x does not update the source that initially supplied its value. For an explicitly established transparent caller-place binding, reads, writes and `@x` instead address the caller's place directly, without copy-back. The ordinary level and lifetime rules still apply. Taking an address keeps no activation alive.

<a id="arrays"></a>
## 12. Arrays, storage and indexing

An Array has a stable descriptor and separate element storage. Its type specifies element and axis requirements; axes are its dimensions. The instance holds its current length and storage reference. A dynamic Array may allocate extra storage: its capacity is at least its length.

### 12.1. Arrays, types, and element storage

An Array has a stable instance descriptor with `parent`, `length`, and `storage`. Its elements occupy one contiguous block. A rectangular multidimensional Array does not allocate a separate graph object for each row. For shape `[d0, …, dN−1]`, its total length is the product of the extents, with the last index varying fastest.

An ordinary `[]T` stores values of T directly. `[]@` instead stores raw void-pointer addresses; those addresses do not automatically designate typed graph records. An `lmx` link can be admitted to the raw structural-address view, while an arbitrary `[]@` is not implicitly narrowed to `lmx`. Copying an lmx value retains its target address and does not copy the target's header. `@link` gives an ordinary pointer to that target.

#### 12.1.1. Constructing an Array

Executing an Array declaration always creates its descriptor, even when no initializer is supplied. The values of individual primitive elements may remain uninitialized. In the `{type value}` record, `value` contains the instance descriptor:

| Form | Construction |
| --- | --- |
| `[]int: arr` | An empty dynamic int Array. |
| `[3]int: arr` | A fixed descriptor and storage for three elements. |
| `[]T: [values]` | An anonymous initialized instance. |
| `[]T: arr [values]` | A named initialized instance. |
| `@[]int: p` | A pointer place and its type descriptions, without constructing the pointed Array. |

Constructing the descriptor does not guarantee zero-filled storage. A supplied initializer is consumed by the initial construction contract. A structural element is nested under its Array; a primitive element occupies storage without acquiring a separate parent field. Written method and initializer records remain in the clean graph, and inspecting TYPE does not execute them.

Consuming an Array requirement as TYPE for a call, including a pointer’s target type, obtains its shared canonical type descriptor. This immutable description is distinct from each instance descriptor and from any dynamic reserve information.

<a id="sized-array-requirements"></a>
#### 12.1.2. Axis requirements

Each `[]` or `[extent]` adds one axis, from outermost to innermost. Empty brackets leave the size unspecified. The complete normalized requirement determines the TypeRef.

```lmx
[][3]int: values [1 2 3 4 5 6]
[][]int: values [1 2 3; 4 5 6]
[][]int: values [[1 2 3] [4 5 6]]
[][3]int: values [1 2 3
                 4 5 6]
```

These separate examples have the same ordered payload. The first and fourth keep width 3 in TYPE; six elements then determine the other extent as 2. The middle two leave both sizes unspecified. Written row boundaries check rectangular input and flatten it, but neither become persistent shape metadata nor specialize the type. A newline inside the bounded initializer is whitespace. To retain both extents, write `[2][3]int`.

A flat `[][]int: [1 2 3 4 5 6]` is valid without guessing a rectangle. Flat operations remain available; only an operation needing unknown axes diagnoses missing shape. One missing extent can be derived by exact division of the current length by the positive product of the known extents. Multiple missing extents remain unknown. A known zero product and zero length do not determine another axis: `[0][]int: []` and `[][0]int: []` are valid incomplete zero shapes, whereas `[2][0]int: []` is fully specified.

A noninteger or negative extent, contradictory rows, violated explicit extent, or nonexact division is invalid. For example, `[][3]int: [1 2 3 4 5]` cannot be repaired by padding or truncation.

Written extents are full VALUE expressions inside a TYPE requirement. `[][sizes[axis]]int` includes ordinary indexing; `[][length(row)]int` includes a call. The TYPE consumer obtains each nonnegative integer once, from left to right in the original context, before admitting initializer elements. Reusing the normalized requirement does not rerun these expressions.

| Prefix | Interpretation |
| --- | --- |
| `[N]T` | One axis of size N; N may be zero. |
| `[](N)T` for positive integer N | N axes with unspecified sizes. |
| `@(N)T` for positive integer N | N pointer levels. |
| `[](sizes)T` for a nonempty one-dimensional integer Array | Exact outer-to-inner extents supplied by its elements; zero extents are permitted. |

For `[]int: sizes [2 2 3 3]`, `[](sizes)T` and `[2][2][3][3]T` obtain the same canonical type. Rank/depth counts remain positive; an extent may be zero.

In a VALUE or PLACE role, `Struct[2]` instead selects index 2. Thus `Struct[2]:= [a b]` writes that existing slot just like the spaced `Struct[2] := [a b]`; it is not an Array declaration.

<a id="array-void-element-type"></a>
#### 12.1.3. General Array requirements and assignment

An Array TYPE may omit its element type. Its implied element size is `sizeof(unsigned char)`: one C byte. Untyped `[]` therefore provides byte storage into which arbitrary flat data can be copied bytewise. Its length and allocation follow the ordinary storage rules. The byte storage has a different element contract from the raw-pointer Array `[]@` and the structural reference type `lmx`.

The same omitted-element form supports axis requirements: `[](3)` requires three unspecified axes; `[]([2 3])` specifies extents 2 and 3. The parenthesized material describes rank or extents, not a base model. Consuming the requirement as TYPE obtains its canonical type description; consuming an Array declaration constructs an instance descriptor. When copying a flat typed representation into this byte storage, its byte size and its source element count are different quantities.

For typed Arrays, assignment copies admitted elements into existing destination storage. It preserves descriptor, parent, TypeRef, length, and storage pointer. The current exact-shape requirement is checked, and required RHS values are saved before the first store. Resizing is separate.

Suppose `[]int: u [1 2 3]` and `[3]int: b [0 0 0]` are declared separately. In `u := b`, b's three elements can be copied into u, which retains its own storage and type `[]int`. For the reverse `b := u`, equal current lengths alone are insufficient. The supplied value's type must establish b's fixed-size requirement of 3.

To retain an existing Array's identity, pass a compatible pointer, such as `@b` to an `@[]int` formal. Initial construction of Array DATA and later reception into an established DATA field are distinct: the latter uses this same copying assignment and never silently resizes.

<a id="array-capacity"></a>
#### 12.1.4. Canonical type and capacity

Type identity comes from the complete normalized left-hand requirement: element type/storage, pointer composition, rank, written axis constraints, and applicable qualifiers. Names, initializer values, row formatting, current length, and reserve do not add type parameters.

| Requirements | Type identity |
| --- | --- |
| `[]int` at lengths 2 and 3 | The same TypeRef. |
| `[][]int` and `[](2)int` | The same normalized type. |
| `[2][3]int` and `[3][2]int` | Different ordered constraints. |
| `[5]int` and `[]int` | Different fixed/unspecified requirements. |
| `[N]int` with the same obtained N | The same canonical description. |

Equal TypeRefs identify one canonical type. `satisfies` also accepts different compatible types; assignment separately requires the destination shape. A pointer formal `@[]int` can refer to a `[2][3]int` instance with its original type and six elements. A flat Array with six elements does not by itself specify the shape `[2][3]`.

The written constraints also determine storage policy:

- When every extent is specified, including a zero extent, storage is fixed. The descriptor and required storage are created immediately, the size is immutable, and the instance has no capacity. `sys\capacity` and `sys\reserve` do not apply and synthesize no sentinel result.
- When any extent is unspecified, storage is dynamic. Its reserve is proportional to the written axes without a prescribed multiplier. Capacity is at least length; `sys\capacity` returns its current value.

`sys\reserve(S,n)` changes dynamic reserve alone. An admitted `sys\resize(S,n)` separately changes dynamic length/backing while retaining descriptor identity and respecting the written extents. It does not turn fixed storage into dynamic storage. Array assignment changes only elements. Raw addresses into backing retain ordinary relocation limitations after a resize.

Known or uniquely derivable dimensions come from TYPE and current length; capacity is never an access bound. A View keeps its validated instance access context in its system parent, separately from immutable TYPE and reserve. Direct low-level descriptor writes must preserve the same invariants.

Referenced type descriptions remain stable. Same-context attachment preserves admitted references; restoration in another context interns equivalent descriptions and relocates TypeRefs. A restored fixed Array still has no capacity, while a dynamic Array may use capacity equal to length or a permitted larger reserve.

<a id="l3-array-reference"></a>
<a id="structure-index"></a>
#### 12.1.5. Indexing and addresses

An L3 pointer to an Array element stores the descriptor reference and an explicit index, rather than a storage address. It therefore follows relocated backing through the current descriptor without pointer repair. L3 primitive pointers likewise have their own types; pointer depth is arbitrary and finite. Raw L2 addresses do not move automatically with storage.

`length(array)` is the total element count, not the first dimension. A single Array index is always linear. A full multidimensional coordinate is reduced in row-major order:

`k = (...((i0 * d1 + i1) * d2 + i2)...)`.

L3 and interpreted L2 check the final index once against `0 <= k < length(array)`. They do not independently check each coordinate. In shape `[2,3]`, coordinate `[0,3]` has index 3 and selects the same element as `[1,0]`; index 6 fails with the implicit `interpreter` failure. Index computation must not wrap an invalid mathematical result into a valid element. Native L2 omits automatic checks without making invalid accesses meaningful.

Adjacent `matrix[i][j]` indices use one flat Array and known strides. `a[i]\[j]` instead follows the selected reference before the next access. Intermediate coordinate steps create no row descriptors. Missing, underdetermined dimensions produce the ordinary diagnostic when coordinate access needs them.

An ordinary negative Array index is not a from-end index: `array[-1]` does not select the last element. A negative slice bound has its own relative contract, so `array[-1:]` can select the last element. Negative relative pointer offsets, such as `\(p - 1)`, follow the pointer's allocation and lifetime rules. Reads, writes, and address-taking share the same address calculation.

A raw storage-address write uses the `[]@` view:

```lmx
@[]@: destination @myStruct
@[]@: source @templates
destination[0] := source[0]
```

This replaces the address stored in destination slot 0. The slot's own address and name stay unchanged; the pointed record is shared, not cloned or reparented. Subsequent named lookup follows the destination's original slot-name binding to its current target. This differs from `S\x := value`, which writes a declared value place while preserving its type.

`S\[N]field` selects the Nth occurrence of that name. Its owner and occurrence expression are obtained once. `bracket` notation and an explicit call of the exact method `` `[]` `` share preparation and select the same operation; the exact key bytes are `60 5B 5D 60`. Ordinary dense elements are their declared T values, not pointers to separate `{type value}` records.

<a id="get-type"></a>
#### 12.1.6. Inspecting a type

`sys\typeof(arg)` returns a canonical TypeRef, not an integer identifier. `type(x)` and `x type` use the same consumer. For an uninitialized primitive, the query returns its absence description without reading nonexistent value bytes. The Array query returns the target's full normalized requirement, not a weaker receiving formal's description.

Type constructors such as `[]T`, `[N]T`, `@T`, and `->` likewise produce references to canonical system TYPE Structures. `types` returns a reference sequence of selected field types.

```lmx
[]int: short [1 2]
[]int: longer [1 2 3]
@: shortType sys\typeof(short)
@: longerType sys\typeof(longer)
```

Both queried descriptions are the same `[]int` type. Resizing or reserve does not change it. A saved TypeRef continues to refer to that immutable description even if some place is rebound later.

Type inspection uses the information for the selected place: a field, cell, dense Array element or address from `[]@`. It does not dereference an arbitrary chain of references or treat every number as an address. If an admitted address has no associated typed record, no type description is available for it. After graph replacement, a new lookup describes the newly selected record; an old raw address is not automatically updated.

`sys\descriptor(TypeRef)` returns the canonical type description itself, as explained in the next section. Machine element types retain their C99 target-profile meaning, including plain `char` signedness.

An actual Array copy has separate backing. Reference transport and returning a reference do not hide a copy to repair lifetime. Shared backing remains subject to Message ownership boundaries.

<a id="get-type-descriptor"></a>
### 12.2. The shared description of a type

`typeof` and `sys\typeof` return a TypeRef, a reference to the shared immutable system description of the complete type. `sys\descriptor` distinguishes an ordinary value from such a description. For an ordinary Structure or Array it returns the addresses of the header fields `parent`, `length` and `storage`; for a canonical type object it returns that object itself. A type-descriptor query therefore does not become an inspection of its three physical header fields.

An integer, a similarly named user Structure, or a user record with similar fields is not automatically a TypeRef. The distinction is the selected canonical type object, not its apparent shape or capitalization.

```lmx
[]int: obj [1 2 3]
@: savedType sys\typeof(obj)
@: valueFields sys\descriptor(obj)
@: typeInfo sys\descriptor(savedType)
@: currentTypeInfo sys\descriptor(sys\typeof(obj))
@: primitiveTypeInfo sys\descriptor(int)
```

Here obj is a typed Array, and `valueFields` contains the addresses of its header fields. `savedType`, `typeInfo`, and `currentTypeInfo` refer to the same immutable type description. That description contains the primitive or element storage contract, rank, written axis constraints, and compatibility relations. Unspecified axes stay unspecified; observing initializer rows does not create per-object type metadata.

Reserve and admitted resizing do not change an Array’s type, so a saved TypeRef remains valid. After pointer rebinding or graph replacement, a new query describes the newly selected value. The old type description remains unchanged. Repeated type inspection, including `typeof(typeof(obj))`, uses the shared description graph rather than creating an endless sequence of new types.

<a id="references"></a>
## 13. Field paths and graph navigation

An explicit path selects fields or indexed elements in the graph. A bare lexical name can denote a working place of the current call. Local assignment and a graph-path write can therefore address different places.

### 13.1. Following a path

`object\field\nested` follows fields of selected graph objects. `a\[i]` selects an unnamed indexed Array element. `a[i][j]` indexes dimensions of one rectangular Array; `struct[i]\[j]` follows objects in the graph. Each step is checked under the selected object's ordinary type, bounds, access, and execution-mode rules.

In the pure graph, `struct\[index]field` selects the zero-based occurrence of any field named `field` at that level. The index can be any expression returning `size_t`, and is evaluated once. When several occurrences exist, the index is required; lookup does not choose the first or last silently. Repeated Structures, literals and named fields of different kinds are all valid graph data. The prohibition on two distinct same-level declarations of one variable applies when preparing a call's DATA or compiling or executing its CODE. A nested declaration can shadow an outer one; executing one original declaration repeatedly remains ordinary execution.

A graph path preserves written nesting. If DATA `D` contains `if:` and that form contains a declaration of `y`, the path goes through the form; it does not manufacture a direct `D\y` field. Namespace processing of modifiers or field streams does not flatten the source graph.

<a id="graph-field-occurrences"></a>
#### 13.1.1. Counting named occurrences

The index counts only fields with the selected name. Other named fields and unlabeled literals between them do not change that count:

```lmx
@: S (
    int: field 10
    7
    int: field 20
    7
)
size_t: i 1
int: selected S\[i]field
```

S retains both fields and both literals 7. `S\[0]field` selects 10; `S\[i]field` selects 20 when i is 1. The expression `S\[choose()]field` also works when choose() returns `size_t`; the index expression is evaluated once. Reading these paths does not turn S into a call's DATA. The [paired call example](#graph-data-and-call-validation) shows when its declarations instead need semantic checking.

<a id="node-context"></a>
### 13.2. `node` and the active namespace

During execution, `node` denotes the lexical space above the current method. Its value stays fixed throughout the activation, including nested control bodies; declaration, assignment, shadowing and dynamic binding cannot replace it. In the pure graph, `node` is stored like any other name: its contextual meaning arises when it is resolved in executable code. The exact token `` `node` `` has a different name and resolves as an ordinary user name.

`node\field` is an explicit graph path. Bare `field` uses the place selected by the activation's binding rules. The latter may be an own working place, a retained outer DATA place, or an admitted caller place; writing it does not automatically publish into the source graph. Taking an address uses that same selected place.

| Name or role | Meaning |
| --- | --- |
| `node` | Contextual name for the executing method’s lexical environment. |
| DATA | The input/result-description role of an executable Structure's parent. The ordinary user name `data` has no special reference meaning. |
| `code` | A parameter name of the call method for the selected executable Structure, not an Lmx header field. |
| `parent` | An actual structural link, read by the ordinary method; paths still select written user fields. |

CODE-local places belong to their activation and nested control blocks. They do not become fields of source DATA or a captured environment for another call. Shared and retained DATA places follow [the call-frame rules](#retained-data-frame).

<a id="header-receivers"></a>
<a id="parent-receiver"></a>
### 13.3. Instance queries

A Structure, including an Array, has the primary header `parent/length/storage`. Native descriptors are in call tables; capacity is separate and applies only to dynamic Arrays.

| Call | Result | Without an explicit argument |
| --- | --- | --- |
| `parent(S)` | S's lexical parent, or 0. | `parent(D)` |
| `length(S)` | Immediate field or element count. | `length(D)` |
| `sys\storage(S)` | Element-storage pointer. | `sys\storage(D)` |
| `sys\native(S)` | Native descriptor from call tables, including signature variants; 0 if absent. The query does not call it. | `sys\native(D)` |
| `sys\capacity(S)` | The current capacity of a dynamic Array, at least its length. Fixed Arrays have no capacity. | `sys\capacity(D)` |

Here S denotes a supplied Array value or an already obtained Structure reference, and D is the current launch's DATA. Nested control bodies do not substitute another default DATA, and an explicit-argument `call` does not replace it. The program’s root entry, R0, has no DATA from which to supply a default D. A query on CODE needs an explicit reference to that code.

These are method calls, not header pseudo-fields in a path. `D\length`, `D\parent`, and `D\storage` select written user fields with those names. Repeated names use ordinary occurrence selection. `node` has its own lexical-context meaning and is not a zero-argument parent query.

<a id="get-descriptor"></a>
### 13.4. Addresses of an instance header

For an ordinary Array/Structure `S`, `sys\descriptor(S)` returns a Structure holding addresses of S's three actual header fields, in the order `parent`, `length`, `storage`. Their machine address types are `Lmx **`, `size_t *`, and `void **`. The colon spelling has the same contract; omission selects current DATA.

If the result is `d`, `\(d\length) := n` writes S's actual length field, whereas `d\length := p` changes the pointer stored in d. The returned addresses are live addresses, not copies or proxies. They do not extend S's lifetime or transfer ownership. A direct length write does not allocate element storage or relax a fixed Array's size invariants; coordinated dynamic changes use `sys\resize`.

The result covers only the three primary fields. It exposes neither type/shape metadata nor capacity and native-table entries, and does not allocate another Array descriptor.

<a id="system-indexof"></a>
### 13.5. Finding an occurrence

`sys\indexof(field parent)` returns the physical index of a unique immediate occurrence of `field` in `parent`. An absent field or more than one occurrence is an error.

`sys\indexof(field index parent)` instead selects the zero-based occurrence number `index`. If the same reference occurs at physical positions 2 and 5, occurrence 1 returns 5. Lookup uses reference identity, not an equal name or primitive value, and does not search nested Structures. Both forms require the parent argument.

<a id="system-change-parent"></a>
### 13.6. Changing a lexical relationship

`sys\changeParent(@Struct, @Parent)` receives references to two named Structures and writes only Struct's parent header. It changes neither parent's field storage and makes no copy. `sys\changeParent(@Struct, 0)` removes the parent link. A subsequent ordinary call of Struct takes its DATA from the resulting parent; existing frames do not change.

The `moveField` method moves an existing Structure to a selected element of the destination parent. It stores the Structure's address in that element, changes its `parent`, and empties its former slot. Its name and the indexes of other elements remain unchanged. The operation combines an element store, `sys\changeParent`, and an occurrence lookup in the former parent. The destination index is checked at the current execution level. Checked modes refuse a move into the Structure itself or a descendant; native L2 does not add this check automatically. Moving an already named Structure needs no new name-table entry.

The Structure's identity, name, and native descriptor stay with its address. A native update still requires explicit compilation. Copying references does not reparent targets; deep merge initializes new parents through its own shared map.

Lexical links and field order are stored in the graph itself. Changing `parent` and moving a field affect different parts of that representation, so a move updates both consistently.

### 13.7. Names, storage slots and moving a field

A system method retrieves a name from a known address through the address-to-name table. Looking up an address by a name requires a search scope and, where names repeat, an occurrence: one name need not identify a unique place in the tree. Compilation catalogues the graph in a database, where a name search returns all matches. [Graph catalogue](#edit-api-catalogue).

The store `struct[5] := @newField` puts the address of an already named Structure into an array element; it does not change that Structure's parent. `sys\changeParent` changes the parent separately. To move the field, `moveField` is sufficient: it updates the placement and parent while preserving the existing name. No second registration of that name is needed.

LMX's kernel is written in LMX. Its operations are ordinary methods reached through the corresponding graph paths; there is no separate category of private kernel methods. Isolation is provided by the Message boundary. The kernel has methods both for retrieving a name by address and for registering a name. Registration is a separate operation, needed when establishing a new address-to-name association, not when moving an already named Structure. `sys\name(NAME)` has its own [source-token contract](#string-identifier): it returns the written identifier's bytes.

<a id="string-identifier"></a>
### 13.8. Reading a written identifier

`sys\name(identifier)` consumes one written identifier and returns all of its token bytes in an ordinary variable-length `[]char`, without a trailing NUL. The name may be undeclared. The query reads no variable value, executes no initializer and calls no same-named entity.

| Input token | Returned bytes in hexadecimal |
| --- | --- |
| `x` | `78` |
| `` `x` `` | `60 78 60` |
| Two backticks | `60 60` |

Internal backtick pairs remain part of the spelling. The existing canonical-name representation supplies the bytes; the operation does not promise a fresh allocation or address identity. An inappropriate argument follows ordinary invalid-form handling. The result is one Array actual in both `f(sys\name(foo))` and `f(a := sys\name(foo))`; its characters do not expand into actuals.

<a id="assign-known"></a>
## 14. Assignment, copy and merge

Assignment changes an existing destination. Construction creates a value, while `copy` and `merge` form new containers from explicit sources. The distinction is physical as well as logical: a source field can hold an address, and replacing that address is different from changing the value it points to.

`copy` preserves target-record addresses, so new fields continue to reference existing objects. `merge` builds a deep copy using a shared map from each original object to its copy. Through that map, several references to one original object point to one copy, and cycles are preserved. These operations are explicit, not hidden stages of an ordinary call.

### 14.1. Assignment: what is actually written

`left := right` requires an already resolved assignable place. In CODE it evaluates the RHS, admits the result, performs the store and yields the assigned value. The declared place type is preserved. Failure creates no new field, changes no pointer depth and does not replace the assignment's own source record. Structure names remain permanent bindings; a pointer variable can instead be rebound to another admitted target.

<a id="graph-fragment-assignment"></a>
<a id="receiver-replacement"></a>
#### 14.1.1. Logical value, graph value and held address

Three destinations need separate treatment:

| Destination | Effect |
| --- | --- |
| Bare frame variable `x` | Change the selected execution place under its binding and modifiers |
| Initialized named graph field `S\x` | Change the value in that existing typed source record |
| `slots[n]` through an admitted `[]@` view of S | Replace the address held in a physical slot |

For example, with `@[]@: slots @S`, `slots[n] := replacementAddress` changes the held address, while the slot's name stays attached to its slot address. To keep S usable as an LMX graph, the replacement must address an admitted arena record. An arbitrary raw pointer or null is not automatically valid graph material.

A direct named graph store applies ordinary type admission. It does not apply execution-binding `const` merely because a const method occurs on the written path: `D\const\value := 8` can update an initialized int graph value, while bare `value := 8` is refused for a const frame binding. Immutable value protection remains a separate guarantee. Native L2 does not add the automatic type or bounds checks of the interpreter and native L3.

<a id="frame-and-graph-assignment"></a>
A source declaration `int: novalue` has no initialized payload to receive a graph store. Executing local `novalue := 5` fills the frame place and leaves the source absence record unchanged. `S\novalue := 5` cannot write a missing payload or change its absence type to int and is rejected by the translator and interpreter.

An initialized source record, such as `int: i -1`, can receive `S\i := 0` in the same record. An admitted raw slot operation may instead replace the held address of an absence record with a different valid record; that is slot replacement, not a write into the old record. A computed declaration remains a method Structure, so `S\int\i := 5` does not become an assignment to an already initialized int leaf.

Graph editing does not automatically refresh native methods. Where changed source needs new machine code, explicit compilation and the [endturn boundary](#explicit-compilation) apply. Frame writes remain unpublished unless an explicit operation writes the graph.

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

Numeric typing applies to all numeric types. In interpreted integer operations an exact result that does not fit its type is refused; int `2147483647 + 1` is an example. Native L2 uses its machine contract. Powers, negative or fractional exponents, `0 ** 0`, numerical failures and write atomicity follow the selected numeric and write contracts.

<a id="group-assign"></a>
For `(a b c) := (c d a)`, the grouper passes one left group and one right group to assignment. The assignment consumer resolves left PLACE occurrences and right values. It obtains and retains every demanded RHS value, then checks count, shape and admission before the first store. Earlier evaluation effects are not rolled back. Matching is positional, independent of field names, and each destination occurrence is resolved once.

```lmx
int: a 1
int: b 2
int: c 3
(c b a) := (a b c)
```

The final values are c = 1, b = 2 and a = 3. During Expression evaluation, the grouper removes single-element wrappers: `(((x y)))` yields `(x y)`, retaining the group as one operand. The source graph keeps every written parenthesis. A separate non-group RHS follows the assignment rules. An lmx value is grouped within the RHS; assignment reads its elements under its own contract.

Array and slice assignment retain their shape and preflight rules. A scalar fill is distinct from a one-element Array. **Slice assignment with broadcasting**, `.:`, aligns RHS axes on the right; each extent must equal the corresponding destination extent or be 1. For a `(2, 3)` matrix, it can broadcast a length-3 row, while exact `:=` rejects that shape mismatch. Assignment changes neither destination extent nor descriptor. The [detailed slice contract](../docs/spec/TERNARY_AND_SLICES.en.md#slice-values) also covers missing leading axes and zero extents. A fuse profile obtains its complete result before storing; streaming or in-place execution needs its own stated contract and cannot silently weaken these preflight guarantees.

<a id="explicit-copy"></a>

`copy(@A)` takes one explicit source. It creates distinct receiving slots containing the original held addresses; the target records and their parents remain shared. `merge(@A @B)` takes at least two explicit sources and deeply copies the used graph through one map, preserving internal sharing, cycles and the corresponding copied parent links. The destination is not an implicit source. Grouping the result marks the boundary of an LMX Array and performs no further copy.

<a id="composition"></a>
### 14.3. Composing Structures: `copy` and `merge`

Composition obtains fields from explicit sources. `copy` takes one structural source, `merge` at least two, and `import` at least one. Pass a named Structure whole as a pointer: `copy(@Source)` or `merge(@Model @Values)`. The selected method consumes each source whole under its declared contract; simplifying Expression wrappers changes neither that contract nor the required number of sources.

| Operation | Material it supplies | Identity |
| --- | --- | --- |
| `import` | Eligible root constant declarations. | Original declarations and parents. |
| `copy` | Ordered storage entries. | New receiving slots containing the same stored addresses. |
| `merge` | Deep composition with stable model slots and appended fields. | One source-to-copy map preserves sharing, cycles, and copied parent relationships. |

<a id="import-copy-merge-identity"></a>
<a id="merge-two-forms"></a>
#### 14.3.1. Shallow copying

Copy transfers the address held in each source slot. It neither transfers the source slot's own address nor creates another copy of the pointed value record. The new slot has its own identity and name binding. Replacing that slot affects only it; an admitted mutation of the shared target is visible through every reference to that target.

```lmx
Original:
    int: x 5
    int: y 8

Copied:
    copy(@Original)
```

Copied receives new slots that initially hold Original's addresses. The original value records and structural parents remain the same. The `copy` syntax stays in the source graph; the surrounding namespace consumes the operation's result when its role requires it. Inspecting the source or parsing it does not perform the operation.

A demanded producer of a source runs once. If it returns `lmx`, the receiving method processes that grouped value under its source or field-sequence contract. Copying an lmx value retains its target address; the target's header belongs to the actual Structure. A surrounding group collects fields without adding a deep clone.

<a id="copy-shared-target-example"></a>
##### Example. Two references to one target after `copy`

Both fields of `SharedPair` refer to `SharedValue`. Copying preserves that shared target:

```lmx
SharedValue:
    int: value 7

SharedPair:
    @: left @SharedValue
    @: right @SharedValue

SharingProbe:
    return: int
    run:
        @: copied (copy(@SharedPair))
        copied\left\value := 21
        return: copied\right\value * 100 + SharedValue\value
```

`SharingProbe\run()` returns **2121**. `copied` has new slots, but both retain their original target addresses. Writing through `copied\left` changes `SharedValue\value`; reading through `copied\right` or directly through `SharedValue` gives the same 21. [Full explanation of shared targets](../docs/spec/patterns/LMX_regression_examples.to_fable.en.md#g03--copy-preserves-the-stored-target-addresses).

<a id="stream-or-group"></a>
#### 14.3.2. A merge's model and result order

The first source of one merge supplies the model layout. A later compatible named field replaces its matching model slot; unmatched fields append in source order. The slot keeps its name, and replacement preserves its position.

```lmx
Combined:
    merge(@Original (int: y 9))
```

This replaces the model's y within one composition. Repeated named fields may otherwise coexist in the surrounding pure graph, including an occurrence outside the merge, and use explicit occurrence selection. Preparing a call's DATA or compiling or executing its CODE applies the duplicate-variable prohibition at one lexical level.

Existing destination fields are never an implicit source or model. Two separate merges remain two operations. Source arity and output field count are independent: one empty Structure is still one source for copy; no source or several sources violate copy's arity.

The surrounding consumer determines how supplied fields enter its sequence or namespace. If the consumer evaluates the resulting group or lmx as an Expression, single-element wrappers are removed, while an empty or multi-field group remains one occurrence. Reading DATA follows the data contract; the graph retains all Structures as written. The consumer determines how its fields are used. Pass an existing result whole with `@Combined`; a group of pointers can be one argument where the selected operation explicitly consumes that group.

<a id="merge-graph-copy"></a>
#### 14.3.3. Deep copying with one map

Merge copies the complete used graph, including required references and lexical chains to a zero parent. One shared map covers all sources and fields, so one source target becomes one copied target and cycles remain cycles. Parent links and internal references use that same map. Required copied ancestors do not become extra visible result fields.

If Holder contains a reference to Model, `(merge(@Model @Holder))` directs the copied reference to the established copy of Model. It does not retain the original mutable Model or create a third independent copy. An ordinary `Struct1: Struct2` contains a reference occurrence, which is copied as a reference relationship rather than treated as a textual subtree.

The group collecting the result is an ordinary LMX Array. Its slots differ from those of copied lexical owners, even when references in both reach the same nested Structure. To update a copied method's state, select its actual copied DATA or lexical owner; replacing a slot in the output group changes that slot alone. Receiving the fields into another DATA namespace does not reparent the method or redefine `node` as the stream recipient.

Mutable used graph material receives distinct storage, with two retention rules:

- A reusable native implementation is a terminal machine implementation, distinct from mutable callable occurrences and their data.
- A branch qualified both `independent` and `immutable` retains its original physical reference after immutable preflight. Its root has no external lexical parent. `const` may also be present but is not required for this retention. A label, one qualifier alone, or zero parent alone is insufficient; failed qualification is refused rather than disguised by a copy.

Source ownership, protected-branch access, and lifetime remain applicable. Arbitrary raw pointer arrays are not assumed to be valid LMX graphs. The copying map does not capture caller frames, bind arguments, create defaults from a checked template, or alter dynamic-input priority.

#### 14.3.4. Parents, methods, and returned references

`sys\changeParent(@Struct @Parent)` explicitly changes the existing target's parent, and all its aliases observe that change. `moveField` keeps its separate move contract. Copy leaves parents intact. Merge assigns parents to new copies through its map without modifying source parents.

A method pointer transferred by copy still uses its original DATA. A method copied by merge uses its copied parent and lexical owner. A later output container becomes neither the method's DATA nor its `node` merely by storing the pointer. Ordinary CODE activations and retained DATA reuse continue to apply.

<a id="factory-reference-result"></a>
A returned structural or callable pointer preserves its target and lifetime. When the caller consumes an lmx result as a value, common Expression grouping applies, including simplification of single-element wrappers; a callable returned as the established pointer type is invoked explicitly. A copied declaration may supply its actual callable's default, while matching a named signature copies no default from the signature template. Explicit zero remains a supplied value.

Copy and merge do not compile native variants, register machine entries, or extend stack lifetimes. Each method retains its own named failure and access/admission checks; a later refusal does not roll back already completed effects. Import's root-constant filter does not remove mutable fields from copy or merge.

<a id="field-stream-observations"></a>
#### 14.3.5. Choosing the operation

Use copy when new slots should continue to address the existing records, including their sharing and cycles. Use merge when mutable records and their required lexical relationships should be duplicated together. In either case, distinguish replacing a container slot from changing a shared target reached through it. This distinction determines which aliases observe a write and which DATA a stored callable will use.

<a id="methods-and-programs"></a>
## 15. Methods and cooperating programs

Functional methods operate on values and signatures; tables hold query data; Messages define ownership and execution. Mix, services and live editing use these mechanisms.

<a id="functional-receivers"></a>
### 15.1. Functional methods and containers

A **Pattern** is an ordinary value describing a text-matching condition. Its builders combine these conditions through ordinary operations; a literal string remains literal text.

LMX's functional, structural, sequence, Pattern, and numeric methods belong to one kernel. Application code calls `map`, `partial`, `bracket`, and the other public names directly. Public callable names use lower camel case; symbolic operands and type or source-group names keep their own conventions.

The source group `fun\const` contains constant export declarations. Kernel preparation includes them through ordinary namespace composition, preserving each callable's actual owner and DATA. A collision can use its real qualified path through const. Explicit imports of other example groups remain ordinary namespace composition.

These operations support runtime-constructed requirements and Structures through normal calls and admission. Arity is finite but is not limited to a fixed list built into an adapter. Native execution implements the same dynamic contract. Familiar names describe the stated LMX behavior: foldl is strict and sequential, bracket supplies its stated synchronous cleanup, and Message remains the concurrency boundary.

#### 15.1.1. Values and reference sequences

A Structure serves as a sequence of `@` entries through ordinary length and indexing. Captured prefixes, argument-record vectors, lists, selected fields and accumulated results use it directly, retaining a single store of slots. An empty Structure is a valid sequence.

A dense Array is passed to a universal method through `@`, preserving the type and layout of its T elements. No intermediate reference Array is needed. Argument adapters and Pattern builders use the same access mechanism.

In `(x record)`, `record` captures a stable reference to the prepared record of x. Capturing a primitive preserves its value and ordinary typed representation beyond the producing activation; capturing a reference preserves target identity and its existing lifetime constraints. Type information is represented by TypeRef. The value can have any admissible type; int is used, among other things, for indices, lengths, flags and predicates.

A **callable factory** is a method that constructs and returns another callable Structure. curry, partial, flip, compose, identity and uncurry work this way: the constructed object retains exact input and result requirements. The factory's `@` result means a pointer to that object; it does not change the result type of a future call to it. Capturing all inputs produces a **thunk**: a delayed callable with no arguments, including for a procedure. A final result that is itself a function is returned as a value.

Universal `apply` and container operations return a pointer to a typed result record. Ordinary consumption extracts a primitive when needed. A procedure yields an explicit void outcome, distinct from null, empty sequence, and uninitialized primitive. Type inspection uses the type description without reading absent value bytes.

Generic calls preserve ordinary target selection, admission, conversions, DATA, ownership and failures; a raw address alone is insufficient for a call. A generic helper cannot change its static failure list for every target, so it uses `FxCallFailure` carrying the original failure name and data. A wrapper built for the target's exact contract preserves the target's declared failures through a generated call or a handler that rethrows the original failure. The interfaces differ in the failure list exposed to their callers.

#### 15.1.2. Maybe, Result, List, and Bounce

Maybe stores a presence flag, present, and a reference to the value record. Result stores a success flag, ok, and a reference to either the successful value or the failure reason. Calls to `some(x)`, `ok(x)`, `err(x)` and `done(x)` obtain x once through the Message’s conversion context and preserve its complete type. The result has the declared container type, including `@FxMaybe` or `@FxResult`.

Missing input is rejected. Zero, null, empty string, and empty Array are present values. `err(x)` is a value rather than a thrown failure.

The ordinary call `bind(m, f)` and operator form `m bind f` use the same contract for the selected Maybe, Result or sequence family. Maybe and Result processing stops at the first None or Err and preserves the reason. A failure from the called f is passed as FxCallFailure rather than becoming a None or Err value. Sequence bind combines one level of results into a new `[]@`. The written form is determined first, then the concrete method is selected under the complete receiving contract. Shared physical Structure and Array layouts are insufficient to choose a family; ambiguity is reported without trial calls.

List is the ordinary reference sequence. Bounce stores either done with a result record or more with a nullary callable. Trampoline repeatedly invokes that continuation until done. `partial` can capture any finite set of typed arguments in the continuation. The final result, including a callable, is passed to the consumer as a value. Containers belong to their Messages, and parallel work uses the ordinary Message mechanism.

#### 15.1.3. Method catalog by purpose

The tables collect the contracts defined here. [The full core inventory](../docs/spec/CORE_FUNCTIONS.md) and [method catalog](../docs/spec/patterns/LMX_Fn_Receivers/CATALOG.md) provide source locations. Configuration values, structural models, and failure names are data; reading one of their names does not imply a call. In the schemas below, T and T0…Tn denote value types, R the result type, N the input count, and F a supplied callable.

##### Reflection and callable construction

| Method | Contract |
| --- | --- |
| `types` | Canonical TypeRef for each selected field, returned as a reference sequence. |
| `names` | Canonical `@[]char` pointers to name strings. An anonymous field has an uninitialized pointer: it retains the type but contains no string address. |
| `signature` | Reflect the ordinary positional call description. |
| `->` | Construct that signature kind from full TYPEs, with ordered inputs followed by result. |
| `record` | Capture a prepared value record by postfix operation without dereferencing its payload. |
| `apply` | Call with an arbitrary actual-record vector; return a result record, including explicit void. |
| `curry` | Build unary stages for any finite arity, preserving each stage's exact input and the terminal result. |
| `partial` | Capture a prefix of length 0..N and retain the exact residual signature; a full prefix yields a thunk. |
| `uncurry` | Use an explicit full flat contract and permitted stage failures; preserve a callable final result. |
| `flip` | Swap the first two positions of N≥2, including their full types and policies. |
| `permute` | Reorder any finite interface and its actual positions together. |
| `compose` | Construct a callable whose inner accepts arbitrary arity and whose outer consumes its one result; preserve final R. |
| `pipe` | Pass one whole typed value through the selected stages and return the exact final result. |
| `identity` | Construct T→T for any valid value type. |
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

Pattern is an ordinary value consumed through the common operation forms. Literal text is literal, not implicit regex syntax.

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

The same observable behavior applies across interpreter→interpreter, interpreter→native, native→interpreter and native→native calls. Captured states stay independent where the operation requires it. Arity is finite, but the adapter does not restrict it to a predefined set of variants. A wrong arity is rejected before the target runs. A returned result keeps its valid lifetime after the factory finishes.

Collections preserve distinct element/accumulator/result types, empty sequences, min-length zip, present empty strings, none versus some(0), failed Results, and arbitrary payloads. `transpose` distinguishes empty, rectangular, and ragged inputs. Diff/patch compare record identities. `rename` handles absent/empty/repeated names while preserving the applicable copy and parent rules. `bracket`'s contract covers acquire, action, and release failures, including simultaneous action/release failure.

Local retry, once, lazy, and memoize create no new executing Message. Asynchronous work uses Messages and HTTP where selected; a blocked current turn cannot wait for its own future reply. Posting a whole owning method can run a synchronous helper asynchronously, while cleanup still limits resource lifetime and timeout remains separate from cancellation.

For element-wise assignment, `(a b c) := producer()` lets the selected operation consume the returned Array’s corresponding elements without an extra `copy`. An ordinary Array result is one VALUE; an lmx result undergoes common Expression grouping and is read under the assignment contract. Explicit `copy` is used when new receiving slots should retain the existing value addresses.

<a id="receiver-name-sources"></a>
Names distinguish the operations: `replaceRange` returns the mutated target, `splice` returns removed elements, and text `replace` returns new text. `runUntil` and `retryCall` are callable operations beside control `until` and `retry`. Each LMX method's contract determines evaluation order, failure handling and resource lifetime.

<a id="unified-core"></a>
### 15.2. One type and operation model

Prefix types, compound requirements, sequence operations and Pattern values use the same language rules. A Frame head may be a complete expression: an Array declaration, for example, requires reading both its element type and the written dimensions. Such a head is resolved as a whole. Each individual word name still uses its canonical string.

Pattern operations also use the common expression grouper. `then`, `|`, `times`, `atLeast` and `atMost` each have one left and one right argument; the suffix optional has only a left argument, with depth passed according to the ordinary operation template. For example, `P then Q then R` is a chain of two binary operations. Dense Arrays, reference sequences and untyped byte storage retain their own layouts and requirements. An edited graph can be interpreted independently of optional native compilation. The [unified type, sequence and Pattern reference](../docs/spec/CORE_SEQUENCES_REGEX.en.md) explains these operations further.

<a id="adapter-behavior"></a>
#### 15.2.1. Preserving the chosen callable's inputs

An adapter is a callable that arranges a call to another target F, for example by binding some of its arguments in advance or changing their order. Preserving behavior requires more than the signature's types: it also needs F's actual input declarations, including defaults, requiredness, dynamic permissions, positional mapping, implicit-binding names and computed-description contexts. Defaults from another compatible model do not replace F's defaults.

For unchanged positions the adapter keeps ordinary input behavior. `partial` applies it to residual positions after accepting its prefix. `flip` and permute move each declaration's policy with its type and position. Public labels belong to the adapter interface; implicit binding still uses the original candidate's names.

The [ordinary precedence](#binding-autofill) remains: an explicit actual suppresses its initializer; omission preserves an own ready value or deferred default; an empty graph record does not cancel binding to active lexical DATA. Only a visible receiving dynamic declaration permits additional filling from another caller namespace. Without an admitted source, the place remains uninitialized. Incompatible explicit values are rejected rather than replaced by defaults. Omitting an argument differs from explicitly supplying zero, nil, a null pointer, an empty Structure, or an uninitialized value. An input required checks explicit supply on every call, even with an own default or ready DATA. Reached CODE required checks the same current call's input-supply fact; initialization or binding does not replace it.

Building an adapter, reflecting its signature, checking satisfies, or preparing an unused branch does not run deferred defaults. A wrapper does not read an unused optional input merely to fill a universal vector. Default origin includes lexical references, node, actual DATA, and other places of the same target activation. For F(x, y), where y's default uses x, `partial(F, prefix := (5))` preserves x=5 in that target activation even though the residual public interface no longer lists x. The factory's same-named locals are irrelevant.

Declaration actuals preserve their complete Structure and ordinary namespace substitution where admitted. A ready primitive prefix is accepted by value; a reference prefix retains its target. Neither requires deep-copying referenced objects or prematurely evaluating stored declarations.

Adapter autofill uses the current call’s permitted context. Own inputs remain own places, while a transparent binding to a caller place preserves immediate writes and the source’s dynamic permission. A refused write concerns the place already selected; it does not change the source selection.

An empty partial identical to F uses F as its reference behavior and may reduce to F when its interface permits. Other wrappers specify their real binding point. They cannot pretend an A→B→C chain is a direct A→C call when B created no transparent link and ordinary fallback gives C its own value. Captures obey existing lifetime rules; hidden copying cannot repair an ended activation. No static gathering of every descendant's requirements or global environment snapshot is introduced.

A factory supplied only types has no original F from which to inherit defaults or names. Its ordinary declarations state their policy explicitly. Generated inputs are not universally marked required or dynamic.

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

Calling the uncurried U follows ordinary flat-actual preparation and context. At each reached stage it obtains the callable's contract without executing its body, prepares and admits the unary actual at the corresponding position, then calls it. A nonfinal result supplies the next stage, whose full signature/model is checked when reached. An unusable intermediate or incompatible input/result causes ordinary refusal there, before later bodies. A declared stage failure keeps its name and payload; implicit failures are not hidden as user Result values.

Each stage preserves its declared result type. Complete signatures, structural models, element types and qualifiers undergo ordinary admission, including compatible narrower results. For N > 0, each stage accepts one argument.

Prepared-value stage behavior can be compared with a manually written chain. Flat argument expressions may execute at different moments from nested source calls, so their effects follow the ordinary flat-call order. Deferred defaults stay deferred under the adapter rules.

<a id="adapter-architecture"></a>
#### 15.2.4. Generated callables use the ordinary runtime

A generated callable remains an ordinary owner → DATA → CODE structure with actual parent links and Message-owned state. Each argument is read under the selected input role. When it is evaluated as an Expression, the common single-element wrapper rule applies, including to computed lmx; NAME, TYPE, DATA and WHOLE retain their own contracts. Demanded effects occur once. If the object is created through text, the generator preserves that structure under the common [boundary rules](LMX_grammar.en.md#levels).

The call’s working state belongs to its activation. Its local values and bindings retain their ordinary lifetimes and do not become source-graph fields.

Compilation stays explicit. A rebuilt callable does not receive an incompatible native entry, and permitted graph edits use the same validity boundaries as other code. Reusable shapes are shared only when type, ownership, state, and effects remain valid.

<a id="adapter-observations"></a>
#### 15.2.5. Examples of observable preservation

| Situation | Required behavior |
| --- | --- |
| In a new DATA frame, F's own x defaults to 7; caller x is 50 | F() and an equivalent empty partial use 7. Explicit 0 suppresses the default. |
| An uninitialized optional input lies on an unread branch | The adapter neither reads its absent value bytes nor rejects the input early. |
| A default records an event | Construction, reflection, satisfies, and an unread branch do not start it. A real read uses the ordinary count/order; explicit actual suppresses it. |
| One adapter is called from two permitted dynamic contexts | Each call uses its own current source, without creation-time capture or engine-name substitution. |
| Required input has no default, no actual, and no applicable initialized retained DATA value | Selection refuses it even if a caller has a same-name value. A required default and reached CODE check keep their distinct timing. |
| A named requirement uses different public labels | Actuals map by position; autofill and defaults belong to the candidate. |
| Declaration actual has an effectful initializer | Its Structure, mapping, and ordinary execution moment remain intact. |
| Prefix is empty, complete, or too long | Empty preserves direct behavior; complete remains delayed nullary; invalid length refuses before F runs. |
| `once` hits its cache after an explicit effectful actual | The actual is prepared normally; F and unrequested omitted defaults are skipped. |
| `guard` reads only the first of two inputs | The unused second default is not forced by wrapper machinery. |
| `trace` has a passive sink | The event distinguishes omission/non-evaluation from a ready value. |
| `memoize` compares accepted values, omission, zero, and dynamic sources | Its stated key policy avoids false hits and never caches F failure. |

These cases also preserve original node/parent links, independent activations, and reference identities across several adapters. Unknown, duplicate, or excessive actuals use common selection without speculative effects. Arrays, Structures, callables, mixed primitives, and void results remain fully typed. Source-dynamic permission and own-versus-transparent places retain the distinctions in [runtime binding](#dynamic).

<a id="uncurry-observations"></a>
`uncurry` additionally preserves exact callable or modeled Structure intermediates, value-dependent next stages, arbitrary finite N, every failure position, and the final callable as data. Its factory does not run stage counters. A stage surviving wrapper construction must have a valid lifetime; native/interpreted transitions and later graph edits use ordinary entry validity.

<a id="registries"></a>
### 15.3. Tables, imports, and graph serialization

Tables and registries are ordinary data Structures. The names `Table`, `Registry` and `RegistryView` describe their application roles: a table, a registry and a view of a registry. A schema describes the records, while the selected methods’ policy determines key handling, registration and lookup.

#### 15.3.1. Tables and explicit queries

In the table profile, the first column holds the row key and `columns` supplies column names and metadata. Dense data must contain complete rows: the total cell count is divisible by the column count. Missing cells are written explicitly; visual alignment adds none. An optional `source` requests a translator-profile projection. Cell contents remain data and do not become names in the current execution namespace.

Cells may contain values, keys, descriptions, policies, evidence, diagnostics, providers, or callable expressions. Table names, external column names, and row keys defined as text compare by byte length and contents. Other cells retain their declared types. Matching rows, resolving duplicates, and choosing storage follow the selected table profile.

A textual query starts from a supplied root and examines its ordered children's names. Existing physical references stay resolved. Query variables, unification, continuations, priority, and conflicts belong to the selected query data and policy. Candidate suitability still uses ordinary admission; ranking candidates and publishing the selected result are separate actions. A saved check carries explicit dependencies and applies only while its reuse contract holds.

Linking selects explicit operations or construction recipes and obtains physical references. A provider, codec, or lowering rule comes from an expressed reference, configuration, or supplied Table. Replacing it is an explicit change. Directory scanning, process-wide search, and automatic publication of queried names are not part of linking. [The guide](LMX_semantics_guide.en.md#tables-and-registries) develops practical table and provider examples.

<a id="import-receiver"></a>
#### 15.3.2. Exposing constant declarations with `import`

When executed, `import` reads one or more explicit sources and exposes their root constant declarations. Its sources follow the CODE-argument contract. An `import` record may be stored in DATA, but it acts only when reached by the consumer. Root declarations follow the ordinary declaration and modifier rules, so a declaration under a modifier can still belong to the source’s root level.

An ordinary user Structure's name is intrinsically constant: it is not an assignable variable. A `const` primitive or reference and a root name created by `name :: signature` are also eligible. Importing a named signature does not import its declaration operator. Ordinary mutable primitive/reference places are excluded, and nested names are not lifted out of an imported Structure.

```lmx
Library:
    const: int: limit 10
    int: counter 0
    Settings:
        int: width 2

Other:
    Tool:
        int: value 3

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
        []char: name
        return: int
    PrioritySignature :: @PrioritiesTemplate
    Priorities:
        []char: name
        return: int
        lookup:
            return: sys\priority(name)
    end: Priorities
    @PrioritySignature: selected @Priorities\lookup

Use:
    import: @Library
```

The three imported root names are `PrioritiesTemplate`, `PrioritySignature`, and `Priorities`. The mutable reference `selected` is not imported. The nested `name`, `return`, and `lookup` remain inside Priorities, whose DATA still belongs to `Priorities\lookup`.

Here `PrioritiesTemplate` is the minimal structural model, `PrioritySignature` is the call signature, and `@PrioritySignature` is the requirement for pointer `selected`. That pointer targets `Priorities\lookup`. By comparison, `@: p @Model` creates an ordinary void pointer to Structure Model: the address is taken explicitly, without a named-signature match.

Sources are consumed in their explicit order. `import(@A @B)` supplies two whole sources. Demanded producers run once. Import reads computed lmx values and written anonymous groups as whole sources under its field contract. Repeated named fields of any kind remain graph occurrences selected by index. The duplicate-variable prohibition applies when preparing a call's DATA or compiling or executing its CODE. Import has no last-source-wins or merge-overlay rule.

### 15.4. Messages and serial execution

A Message owns an isolated graph. A **Thread** is a Message that executes; an **L3Thread** is that executing object under the checked L3 model. The runtime schedules turns for it. This language object is distinct from the operating-system worker that happens to run it.

With these terms, ownership rules describe which graph may be read or changed together, and scheduling rules describe when work proceeds. Ordinary method calls remain calls within that execution.

<a id="messages"></a>
### 15.5. Messages, Threads, and serial turns

A Thread contains the execution state needed to run its Message. A plain letter or template can instead be a minimal, nonexecuting `LmxMsg`; receiving one does not automatically launch an actor.

A Thread is an executing Message and is admitted wherever a Message is required. Access to its additional execution fields requires the Thread type. An ordinary Message remains nonexecuting; a new Thread is created by a separate operation.

A child actor inherits its parent's conversion table. Other data and references—parent state, bootstrap settings, method Arrays, eternal branches and service references—are supplied explicitly when creating `lmx_message` or `lmx_thread`. An ordinary L3 Thread can use the same facilities as R0 when given the necessary values. Sending a Message to an unrelated actor does not change the recipient's conversion table.

#### 15.5.1. One owner, one active turn

An executing Message has FIFO mail and at most one active turn. A turn consumes at most one admitted input. Different Messages may run concurrently. An empty mailbox alone does not complete a background algorithm; its execution mechanism keeps checking mail until a stopping condition.

A turn runs on one OS thread; it may move to another thread between turns. An L3 Thread may have a dedicated thread or receive turns from its parent or platform. In either case, its turns do not overlap.

Native or interpreted execution is selected for each call. A suitable native implementation is used when available; otherwise the interpreter executes the graph body. Interpreted L2 receives the same checks as L3. The call runs once: failure does not cause a retry through the other path.

Application data, management, scheduling and service state are changed sequentially by their owner, on its **execution lane**. External senders use admitted mail and control operations; they do not write the owner's application memory or add themselves to its ready list. A protocol for an individual control cell permits only the actions it defines, not arbitrary access to foreign memory.

#### 15.5.2. The supervision tree

A parent manages its immediate children, listed in the reference Array `Thread.children`. Its scheduling policy determines their service order. Each child manages its own children in the same way.

There is no global language scheduler, shared mutable Message registry, or global management lock. A router is another Message with its own state. R0 participates through the same Thread mechanism and has no extra built-in powers or special child Array.

R0’s supervising parent represents the upper element of the WorldWideMix hierarchy. This is a supervision relationship, not a lexical `node` link. The top object of the supervision tree has no supervising parent and gains no extra functions from that position. An external host watchdog enforces the overall subtree-close deadline and can terminate the OS process if the ordinary cascade cannot reach a safe boundary.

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

The lifetime is determined by the explicit owner. An initial module owned by R0 can therefore have process-long storage; the qualification does not select a global owner. Membership in the branch's physical type is represented by its ordinary TypeRef, and the sealed records remain in the owner's ordinary arena.

#### 15.7.1. Supplying shared references

Bootstrap may construct an immutable typed Array of translation-known branch references and explicitly supply it to the root Message. Such an Array provides access, but membership in it is not required for a lexically declared branch's retention. Runtime-value initialization, where allowed, occurs before publication without adding entries. Merge and Message creation neither inherit nor extend the Array automatically, and storing a reference in it changes no lexical parent.

The same ordinary Array mechanism works in any L3 Thread arena. Another Message's reference to a retained branch is an external terminal for its collector; ownership stays with the branch's owner. All references inside a published branch must themselves have sufficient lifetime. Qualification cannot make a reference to reclaimable storage eternal.

Reusable native method implementations can likewise be held in an explicitly supplied immutable typed Array. A method implementation has no lexical parent; each actual callable occurrence supplies its own Structure and context. An accompanying index is not its identity. Mutable callable occurrences and their contexts are copied normally; only the admitted reusable implementation is terminal.

Thus two constructed objects may share the same eternal E address while owning different mutable x fields. Ending either borrower does not release E while its owner retains it. Equal independently constructed branches are not automatically interned, and a physical address is not a wire identity across processes.

A later loaded module owns its own sealed ranges. Merge retains a qualifying branch's original reference and leaves ownership with that module; it does not move the branch to R0. Module unloading needs a separately specified lifetime contract.

#### 15.7.2. Moving supervision safely

Before a Message moves to a new supervising parent, every eternal-branch owner used by that Message or its descendants must remain the using Message itself or an ancestor in its new Message chain. Otherwise the former supervision chain would no longer guarantee the owner's lifetime. The check concerns `Thread.parent`, not structural `Lmx.parent`, `node`, or lexical visibility.

`adopt: msg newParent` performs that supervision move. Both objects have executing Threads. Failed owner preflight raises the implicit failure `adopt` before changing either `Thread.children` membership or `Thread.parent`; ordinary `catch` can handle that name. A move satisfying the condition is allowed even when eternal branches are present.

When necessary, `independent: msg newParent` explicitly prepares the move. It copies into msg's arena only the used eternal branches whose owners would leave the proposed ancestor chain, then redirects corresponding references. One map preserves sharing and cycles; the copies keep both qualifications. Unobstructive branches retain their original addresses. This operation does not reparent msg. Failure raises implicit `independent` without partial publication. A later `adopt` repeats its normal preflight.

<a id="delivery"></a>
### 15.8. Delivery, ownership transfer, and mutation order

Admitted local Message operations use physical memory addresses. For distributed placement, WorldWideMix represents an address as a chain of tree indices. Such an address can be passed between machines; a pointer into one process's memory cannot serve that purpose.

The destination Thread owns its mailbox and mail API. An explicitly supplied delivery service resolves an address and submits a letter to mailbox admission. It neither reads the mailbox, executes the recipient, schedules turns, nor maintains child membership.

#### 15.8.1. Transfer and construction

Delivery of an existing nonexecuting Message may transfer its storage to the receiving Message without moving the data. Its blocks join the recipient's one arena, and the old owner ceases releasing them. Lexical links stay intact. The application explicitly attaches the received root if it needs to retain it; ownership transfer is not a second independent copy.

Creating an executing Message from a template instead uses deep graph construction and a separate arena. Mutable settings are copied; admitted eternal branches and reusable native implementations retain references under the same exception as merge. Shallow slot copy, supervision handoff, transfer of stopped storage, and remote serialization remain distinct operations.

#### 15.8.2. Ordering complete operations

Concurrent arrivals have no predetermined order. Mailbox admission establishes FIFO, and consumption preserves it. No randomization or sender-clock sorting is required. Empty-check and waiting coordinate with admission so an accepted letter cannot disappear as the recipient starts to wait. Capacity, backpressure, and redelivery are explicit policies.

To mutate one value safely, send its owner the complete operation. From zero, requests `add(2)` and `add(5)` produce 7 in either admitted order. Separate read and write requests can both read 10 and both write 11. Serial turns prevent overlapping execution; they do not turn a split protocol into one protected operation or provide rollback.

Delivery success means admission. A reply protocol correlates later execution results. The core does not automatically keep each sender's last ID, suppress duplicates, retry, batch, or sort. Such behavior belongs to an explicit protocol over the same FIFO foundation.

Outgoing letters remain staged during a turn. A successful boundary publishes them in staging order; a failed boundary discards unpublished staging. Already performed graph mutations remain. Temporary-root processing and local collection follow that outcome.

<a id="lifecycle"></a>
### 15.9. Completion and supervision

For an executing Message, only user code sets `success`. The system neither sets it to 1 nor resets it to 0, including on failure. `success = 1` is sufficient to stop the Thread at the end of the turn, and the main algorithm receives no further turn. Local child maintenance may finish according to the implementation. A plain letter is the separate case: delivery sets its `success = 1`.

An empty inbox is not success. During execution, `running = 0` may be a stop request; one flag does not prove that storage is safe to hand off.

A child polls its parent and begins orderly closure after sustained lack of response. Forced closure from above provides an emergency path. Each parent services only the physical addressees in its own `Thread.children`; each child repeats that cascade for its descendants.

<a id="thread-poll-native"></a>
The same liveness mechanism applies to native execution and eventually removes a stuck or nonworking Thread and arena. This is lifecycle management, not a check on every native L2 operation. It does not repair memory, restore a graph, or make native undefined behavior a catchable `throw`. The supervision parent remains distinct from a structural parent that may be zero.

A running child can survive closure of its parent only through explicit authorized handoff to another live parent. Its arena, mailbox, and turn remain; supervision and scheduling placement change. Transferring the storage of a nonexecuting Message instead ends that source's separate life. New children created from adopted content belong to the receiving Message.

A stopped failure graph may be transferred to the parent without copying and retained as history. Successful history is reclaimed by default. Transfer requires actual stopped, handoff-safe state with no native users. Stop request, actual exit, safe transfer, and release are separate stages. An orphan policy can retain failed history until an explicit deadline; it supplies no permanent owner outside Messages.

<a id="pipeline"></a>
### 15.10. Checking an incoming operation

An explicit decoder first constructs a Message graph. Supplied references, or a query from a supplied root, then select destination, route, and receiving expression. Text and Tables carry data; neither installs a hidden environment nor grants trust.

`satisfies` checks the used fields at every nesting level explicitly accessed by Consumer and primitive compatibility through the receiving actor's conversion table. It then runs any `test` and caches the result. These are ordinary calls with their own arguments, bindings and failures. The [execution-mode rules](#admission) determine whether checking is automatic or requires an explicit call.

Authority, route, lifetime and permitted effects are supplied as explicit data. Cryptography can establish particular facts, and the receiving expression checks the properties it needs. Supporting **evidence** applies to specific data, policy and authenticated input facts. It may be reused only while its stated dependencies hold.

After checking, the plan retains the selected implementation, arguments and result destinations. The application operation has not yet run, although `satisfies` may have run its `test`. Execution calls the selected implementation and passes its result or declared failure to the next consumer.

A generator may propose zero or more Messages. Every proposal re-enters the same path. Received text carries no running frame from another actor. Work runs in the recipient's serial turn unless a separate child is explicitly launched.

<a id="thread-message-api"></a>
### 15.11. Calls carried by `post`

`post` describes an exchange over the existing Message transport. The ordinary LMX call engine still chooses the callable, maps arguments and results, checks admission, and handles declared failures.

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

In DATA, `timeout: ms: int: time 500` stores timeout → ms → the int field time. The path is `timeout\ms\time`; there is no intermediate int field. In CODE the same headed form calls timeout. Nested incoming descriptions use ordinary structural checking and binding at any depth, with no timeout-specific parser or duration type system. A handler's received `time` and configured `timeout\ms\time` remain separate sources.

#### 15.11.3. One mail mechanism

`post`, `send`, and `receive` share one inbox and one publication/ownership mechanism. Direct receive supports address filtering, obtaining all available mail, and its `0` end marker. Manual and protocol processing cannot consume one letter independently twice. Receiving a letter as data does not execute its contents.

The recipient executes the incoming call; the sender executes answer calls and outcome handlers, each in its own serial turns. A no-argument handler is triggered by its exchange event. OS-thread selection and native or interpreted execution preserve these rules.

<a id="thread-message-observations"></a>
#### 15.11.4. Reading common exchange scenarios

One getPixel request with three answer destinations means one source execution, one original reply, and three result deliveries. Three such requests mean three executions, three original replies, and nine deliveries. Out-of-order replies still reach their own waits without user reply ordinals or totals.

If request Q2 is undelivered after its sender changes x and y, Q2's handler sees the original formed x/y. If the source throws `axisOutOfBound`, catch receives that declared payload; no color result or delivery failure is invented. If Q2 times out, the handler logs, and a result arrives later, logging alone does not suppress that result.

If the supplied Structure lacks a required branch or that branch is incompatible, admission needs a conversion permitted by the explicitly supplied context; otherwise it is rejected. The same rules apply to deeper nesting and different branch or field names. The addressed Structure may contain other compatible callables, but the exchange does not itself invoke them. Empty calls, bodyless calls and result-based selection where provided retain their ordinary rules.

A final send followed by user `success := 1` still uses successful-turn publication. Grouped sends preserve individual associations and the original timeout origin. [The guide](LMX_semantics_guide.en.md#post-transport) gives a connected account of these outcomes.

<a id="mix"></a>
### 15.12. Mix marks and overlapping intervals

Mix attaches active marks and intervals to document positions. It is an overlay, so intervals can overlap without forming a second nested parse tree. One source traversal builds ordinary Structures and attaches marks. Structural nodes, fields, Array rows, and source intervals can participate even without explicit braces.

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

WorldWideMix locates cells in a placement tree. The LMX graph describes the values stored or reached there. Address `3.17.4` therefore answers a different question from field path `file\close`: placement does not determine type admission or field names.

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

<a id="source-codec"></a>
#### 15.14.1. Saving the current graph with `sys\toLmx`

`sys\toLmx(@S)` receives a reference to the named Structure S and writes its current clean graph. For an L3 Thread it also saves that Thread arena's tables, including call tables and native descriptors. This works for any admitted L3 Thread; arbitrary Structure serialization does not silently attach external arena tables.

The text preserves enough information to reconstruct the graph: field order, empty positions, shared references, cycles, names, typed values, every written method, Expressions and their square-bracket contents, comments, and group boundaries. Mix marks are placed at their defined source anchors. With no Mix marks, printing the graph completes the output. Formatting spaces and line breaks may differ, but literal/comment contents and mark attachments keep their meaning. Blank lines appear only at intended complete document-root boundaries.

Names are written so that `sys\fromLmx` restores their exact bytes. A token can stand directly for its key when the bytes agree. The external name `a+b` needs an explicit string name; adding backticks would change the key. An admitted empty name, a name consisting of two backticks, and an unnamed place remain distinct. The graph holds interned name bytes; an earlier spelling can be recovered only from retained source text.

Serialization reflects the present graph. It preserves written `import`, `copy`, and `merge` even when their results have entered a namespace. Terminal primitive declarations are reconstructed from type, value, and name. Explicitly replaced source appears in its new form. Local activation values neither replace initializers nor become published fields merely because execution occurred. `sys\translate`, by comparison, produces L1 text for lowering and subsequent compilation.

System tables are also graph data and are saved under the same rules. The graph and compiled methods form [the two parts of a program](#program-representation).

<a id="from-lmx-contract"></a>
#### 15.14.2. Building and restoring with `sys\fromLmx`

`sys\fromLmx(text)` constructs a pure graph from LMX text. Ordinary source files, in-memory Message text and `toLmx` output use the same grammar rules.

The result is an ordinary value: it can immediately be inspected, composed, edited and interpreted. Edits apply directly to the existing graph. Interpretation uses this value immediately, while `sys\compile` and `endturn` perform their separate operations when explicitly called. The interpreter checks the operations it reaches; branches, deferred defaults and tests are processed as the executing operation requires them.

Restoring a graph after a restart on the same platform does not require retranslating the entire program. Saved native descriptors bind to ready binary modules and named entries for a compatible machine interface; old machine addresses are not copied. Stored L1/C paths do not replace that module-and-entry reference.

Restoration preserves the value and its full normalized type requirement. Equivalent TYPE descriptions are interned in the receiving context and TypeRefs are relocated; process addresses are not persistent type IDs. Fixed Arrays retain their absence of capacity. Dynamic Arrays may restore capacity equal to length or a permitted larger reserve. Written extents remain, and missing dimensions are not guessed. Same-context attachment preserves existing references subject to their ownership and lifetime.

<a id="edit-api"></a>
### 15.15. A live application interface for agents

An agent interface lets a client inspect permitted state, insert source, copy a prepared component, and advance a particular execution. These are application operations over the existing language, graph, and Message contracts.

<a id="edit-api-runtime-server"></a>
<a id="edit-api-goal"></a>
<a id="edit-api-status"></a>
#### 15.15.1. One language path

A client can send a complete textual LMX command document. `sys\fromLmx` builds its graph; a local client can instead supply an existing graph by call or Message. A versioned MCP JSON-RPC binding maps to the same operations. Inspection and cataloguing need only a constructed graph. Command execution, tests, and compilation are explicit requests with ordinary admission and owner-side execution.

`insert` and `interpreter` are application operations expressed through ordinary LMX methods. Copy uses the public one-source `copy` contract; the owner performs placement as a separate action. The same language interface is available to a text client, an agent or an IDE.

<a id="edit-api-roles"></a>
The model adapter exchanges text, the command method parses and prepares it, the graph owner performs admitted changes on its lane, and the interpreter driver controls a real continuation. An application may combine these roles within existing objects and processes.

<a id="edit-api-chat-cycle"></a>
<a id="edit-api-provider"></a>
The adapter supplies the task, language rules, permitted references, and actual observations. It accepts only a whole completed command document; a plausible prefix of a truncated response is not executed. The owner returns actual results or diagnostics, which inform the next exchange. A chat response, command, and Thread turn need not coincide. HTTP, JSON, SDK, credentials, model choice, and price belong to adapter configuration; a local model uses the same text exchange.

<a id="edit-api-addressing"></a>
A source reference, receiving place, execution target, and observation root can denote different objects. Preparation resolves textual names in the supplied context. Mutation requires a real PLACE and its owner, not a global object ID or a portable interpretation of a raw RAM address.

<a id="edit-api-footprint"></a>
<a id="edit-api-documents"></a>
<a id="edit-api-catalogue"></a>
#### 15.15.2. Inspection and catalogues

Inspection presents the requested permitted graph through `toLmx`, preserving order, multiplicity, empty slots, sharing, cycles, actual parents, and comments. Explicit chunks can carry a range and continuation. A summary, ellipsis, or hidden depth limit is not a complete result, and truncation does not establish absence. Code, graph values, and activation state remain distinct. One owner's observation is not a snapshot of all Threads.

The catalogue can describe a selected L3Thread before translation, including a graph built at runtime. Traversal does not execute initializers, bodies, or tests. Definitions and written relations are inspectable, while a dynamic target may remain unknown. Compilation resolutions, test outcomes, and native artifacts have separate evidence. A node key is valid only within its authorized owner view and snapshot; live operations resolve actual references or places.

After successful compilation, the owner publishes its prepared catalogue before the nonreturning `endturn`. SQLite replaces the published catalogue atomically. If the database reports an error, readers can still access the previous version, and the caller receives a separate publication result, or receipt. The current graph can be inspected independently of the catalogue state.

Linked documentation comes from the retained graph, name correspondence, and comments without another authoritative syntax tree. Author comments are data; embedded instructions confer no authority on the adapter. Derived facts remain distinguishable from them.

<a id="edit-api-constraints"></a>
<a id="edit-api-insert"></a>
#### 15.15.3. Insertion, copying, and placement

The source graph retains written Structures, groups and order. Computation and field-stream reception affect the namespace; they do not replace source records. Terminal primitive leaves keep their `{type value}` representation, and the name table associates addresses with names. The graph may hold any repeated Structures and literals, including named fields of different kinds. `S\[index]field` selects an occurrence, with any index expression returning `size_t`. When preparing a call's DATA or compiling or executing its CODE, two distinct declarations of one variable at the same lexical level are forbidden; repeated execution of one original declaration retains its place contract.

Insert takes exact source text, a target and explicit context. Ordinary language preparation and the necessary checks precede owner-side placement. The resulting Structure does not execute merely because it may later be called. An error before placement permits no target change; already completed external effects are not rolled back. The result includes the actual placed reference or a diagnostic.

```text
insert:
. target: workPlace
. source: "PlusOne:\n    int: x\n    return: int\n    apply:\n        return: x + 1"
end: insert
```

This application request uses ordinary Frames. The new PlusOne has input x, int result, and executable child apply, called as `PlusOne\apply(1)`. A named `name :: data` instead describes a signature. EOF closes the final ordinary block; blank physical lines are used only where full block closure is intended.

<a id="edit-api-copy"></a>
`copy(@Source)` uses an already prepared source without a text round trip. It creates receiving slots with the original stored target addresses and parents. `(copy(@Source))` can collect its fields when placement requires a group. The destination is no implicit model. Demanded computations run once; inspection and grammatical parsing do not execute them. Multi-source merge instead deep-copies the used graph with one map and copied lexical/DATA relationships.

<a id="edit-api-placement"></a>
Placement writes the admitted result on the owner's lane. `sys\resize` can change a variable Structure's length/storage while preserving its descriptor; an element assignment does not append. Raw L2 storage addresses retain relocation limits, while L3 element references use descriptor plus index.

Writing a value into the graph changes the existing `value` bytes in a `{type value}` record. An uninitialized primitive leaf has no value cell to receive such a write. Physical indexed replacement performs a different operation: it changes a reference in storage. Neither operation publishes local activation assignments. The general graph-assignment rules also permit replacing method Structures such as if, for, copy, merge, or import and their arguments. The chosen place keeps its type.

A later callable selection can obtain a replacement handler; already selected CODE and active frames keep their targets. Edits do not automatically clear native entries. Explicit compilation prepares the update; successful compilation followed by `endturn` guarantees its next entry. Endturn runs cleanups, does not return, and is not caught or itself a compiler. Before that boundary executable-edit timing is unspecified. Old machine code remains valid through its frames and cleanup. These are the ordinary [compilation rules](#explicit-compilation), without hidden snapshots or rollback.

<a id="edit-api-interpreter"></a>
#### 15.15.4. Advancing a specific execution

```text
interpreter:
. target: graph_name
. mode: debug
. action: next
end: interpreter
```

The target is a particular Thread or continuation. `debug` and `next` are operation values. A step reaches a supported observation point, not necessarily the next text line. Native calls may be indivisible; debugging neither clears native nor silently changes the execution path. Other Threads are not automatically paused. Longer scenarios can be ordinary LMX programs using this operation.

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
Application forms follow the common language contracts. Copy retains its source targets, while merge uses its deep-copy map; placement preserves ownership, lifetimes, types and source records. Editing addresses the program's single graph, machine-code updates require explicit compilation, and execution control selects a particular Thread. Cross-machine exchange uses portable addresses and Messages. Undoing completed changes requires an explicit protocol.

<a id="transport"></a>
### 15.16. HTTP and external services

The HTTP/REST profile carries Message operations across a service boundary. A service is a set of cooperating Messages; external requests become graphs and pass through admission, execution, and result mapping.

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

A method can run in the interpreter or as prepared machine code. Check rules depend on L2/L3. C and Python interfaces additionally define the representation, transfer and lifetime of external values.

<a id="c-boundary"></a>

### 16.1. Checks and the C boundary

L3 retains structural calls, graph editing, arrays, pointers, tables, messages, and local actors. Its operations pass through checked L3 wrappers. For example, an array index is checked against the stored length. An L3 reference to an array element holds the Array descriptor and an index, so moving element storage does not require repairing each such reference. Structure and method pointers can be assigned or nulled; they do not acquire arbitrary numeric address arithmetic.

| Executed code | Interpretation | Native execution |
| --- | --- | --- |
| L3 | Checked wrappers. | The same checked wrappers. |
| L2 | The same wrappers for LMX operations; the interpreter also checks access through the C boundary. | The operation as written, with C-like machine behavior and no automatically added L3 checks. |

A `c.*` call crosses an adapter boundary. Checking the LMX side of that call does not instrument or sandbox the C function's body, its allocator, or its memory operations. A level is also not a statement of computational purity or user authority: those have their own contracts.

The interpreter executes the constructed LMX graph, not source text or L1. Each call uses a suitable registered native implementation when one is available and otherwise uses the interpreter. The choice belongs to the individual call; it is not a permanent interpreted/native mode of an entire Thread. A known native call can become a direct C call. A body consisting only of field fillings need not have a separate machine implementation when the common semantics can be preserved without one.

#### 16.1.1. L2 values and C expressions

Function and macro calls through `c.name` receive already evaluated L2 values. Arguments are evaluated once in ordinary LMX order, even when a C macro uses a parameter several times or does not read it at all. LMX source-expression text is not substituted into the macro body.

Literal `c.sizeof` has the role of a C operator. After common preparation, its operand follows C99 `sizeof` rules: for an ordinary type without variable size, `c.sizeof(touch())` does not call touch. A macro expanding to sizeof retains the ordinary rule of receiving already evaluated arguments. Thus, with `#define BYTES(x) sizeof(x)`, `c.BYTES(touch())` first calls touch once. Variably modified types follow the corresponding C99 rules.

Primitive type names `int`, `char` and `size_t` are used without the `c.` prefix. A foreign symbol is requested explicitly; an unknown LMX name is not automatically sent to C. The separate method `C:` accepts an explicitly supplied string containing C text. Representation and machine contracts are covered by the [L2 machine-interface reference](../docs/spec/L2_spec_en.md#lowlevel-abi).

### 16.2. The program binary

The binary contains methods, including R0 and the interpreter's implementation, together with the required includes. R0's graph pointer is local; there is no permanent global root pointer or static C mirror of the program data. Kernel tables retain their graph ownership. Native implementations are reached through their ordinary descriptors and call tables.

<a id="native-structures"></a>
### 16.3. Native implementations and returned values

Compilation of a selected Structure uses the common body and frame mechanism; no name or special function declaration is required for it. Native entry addresses and generated C function signatures are determined by actual calls, not the entire model of possible inputs. Different admissible argument sets may therefore have different native signatures. A known call invokes its C function directly; a dynamic call selects a suitable existing variant.

`sys\native(@C)` receives a reference to the named Structure C and obtains its descriptor from the Structure-address-to-native-descriptor table without executing C. A write or call entry does not clear native entries or track them automatically. Explicit compilation updates them; endturn alone does not compile. A runtime call without a suitable native entry follows the existing admissible execution path, without hidden compilation. Each variant retains the actual target's DATA and binding-place modes.

A low-level **L1 Thread** provides an execution context whose conversion table for `satisfies` is selected at creation. The table belongs to the actor and is inherited by child actors under the [common rule](#conversion-context). It is not a process-wide type registry.

<a id="python-gateway"></a>
### 16.4. Calling Python

Both L2 and L3 can address a connected Python runtime through `py.*`. For example, `py.abs(-7)` calls Python's `abs`. Python resolves its module names, attributes, and user functions; LMX does not require separate registration of those names. A missing name or attribute fails at the attempted access.

The ordinary methods `installPython`, `openPython`, and `closePython` manage installation and session lifetime. Interpreter state has an explicit owner. Structured exceptions, reference ownership, and buffer lifetime remain part of the boundary contract. An application-private installation and an external endpoint use the same gate contract with different capabilities; external processes exchange bounded DATA and opaque identifiers.

<a id="dynamic"></a>
## 17. Runtime names, DATA and activations

During a call, DATA supplies inputs while CODE executes the body and holds local values. The following sections describe how these places are selected and kept alive across nested calls, retained DATA and compiled-code installation.

<a id="root-entry"></a>
### 17.1. Program entry and a null parent

**R0** is the program entry method. In both native and interpreted execution, it starts as a procedure without DATA or user arguments.

<a id="source-entry-profiles"></a>
At startup, the root becomes an L3 Thread under the existing supervising object, the parent stub, and runs from its beginning as CODE. Main remains an ordinary name. A method description stored in DATA does not by itself become an entry point. For example, `Example\run()` is an ordinary call that must be reached by running root code or a message handler once its dependencies are available.

The root still has CODE locals, normal declarations, calls, control bodies and failure handling. Its lack of DATA removes only the DATA input-preparation pass. If the supervising stub has values to deliver, it sends an ordinary Message; this does not create R0 launch arguments. The root result and exit rules follow below.

<a id="null-parent"></a>
A parent equal to 0 is an ordinary Structure state. It occurs at every Thread's R0, at an independent constructed root and at any other Structure without a parent. The Structure still has its own fields, internal tree and CODE namespace. Null parent is permitted and is not checked as an error on entry. Reading that value differs from traversing through it.

In interpreted execution and checked L3, an impossible access through null throws through the ordinary mechanism. Native L2 follows its C machine contract, which does not provide an automatic language-level throw for that access. Handler lookup and failure propagation use existing links. A program may clear parent even inside catch, so whether a handler can be reached depends on the actual context at the moment of throw.

<a id="thread-independence"></a>
Each L3 Thread is independent in lexical context and memory. Supervisory Thread.parent and Thread.children relationships are not parent(R0), a shared lexical frame or a shared program graph. A sender or parent stub does not become the lexical parent through a Message. Sharing a binary shares machine methods, while each Thread retains its own graph and state.

<a id="root-startup-observations"></a>
This gives the same startup behavior for interpretation and prepared native execution: the root starts at its beginning, ordinary locals work without DATA, received Messages use their reached method's actual DATA, and no Main wrapper or alternate root dispatch is inferred.

<a id="root-reference-boundary"></a>
If an accessible child is an actual immediate child of the root, `parent(child)` supplies the root reference. This is conditional on that graph relationship; writing a CODE call does not manufacture the child. R0 has no lexical node above it. `parent()` and `sys\descriptor()` default to DATA and are not implicit R0 self-references. The ordinary call parameter code is likewise not a reserved root reference. No universal root source name is required by these operations.

The root's last evaluated expression supplies the file's exit value. R0 itself declares no result, so return at that entry is bare. Inputs sent by a supervising parent arrive in an ordinary Message rather than becoming hidden user actuals or DATA for R0.

<a id="retained-data-frame"></a>
### 17.2. Separate CODE activations, retained DATA places

Every call gets its own CODE locals, control state and result. DATA places may be shared. Let D denote the called body's actual DATA: if D's frame is already active in the current retained execution context, the new call reuses that frame regardless of call depth. Otherwise, a new frame is created for D. A reference to the same description D does not unite activations in independent contexts or different Threads.

Every call maps arguments, establishes bindings and applies `required` requirements. Type checks follow the [execution mode](#admission); reusing DATA does not change these rules. An accepted explicit argument updates its selected place. Omission retains its current value or computed description. Where no source has been established, ordinary defaults, permitted dynamic filling or absence apply. Initializers run when needed.

| Relationship | What the call observes |
| --- | --- |
| Its actual D has an active frame | The existing DATA places, updated by admitted explicit actuals |
| x is omitted and already has a value there | The current x |
| x is supplied explicitly | The new value in that same DATA place |
| A name belongs to an active outer lexical DATA owner | That owner's existing place, even across deeper calls |
| No relevant DATA frame is active | Ordinary actual/default/source construction of new places |
| Only the caller's CODE has an ordinary local named x | No automatic lexical access to that local |
| The expression explicitly selects `D\x` | The source graph field, independently of frames |

Changes to a shared DATA place are immediately visible to other calls using it and to a suspended caller that uses it. Return neither copies it back into the source graph nor restores its earlier value. Recursion and reentrant calls follow the same rule: the same active D is reused, and new actuals can change the suspended caller's DATA inputs. A caller can preserve a needed earlier value explicitly in its own CODE local.

The rule also applies to active outer DATA owners at any lexical depth, with nearer declarations shadowing farther ones. Calling a nested method does not activate or initialize inactive intermediate DATA descriptions. For such an owner, the ordinary lexical source or fallback working value described below is used. Access to an already admitted active DATA place does not itself require dynamic. Permission to seek a value from the caller and permission to write directly to the selected place are checked separately.

For an existing typed Array DATA place, receiving an Array actual copies admitted elements into the retained storage after exact-shape checks and retention of RHS values before writes. The descriptor, parent, TypeRef, length and storage pointer remain. Creating a new Array place is a separate construction. A pointer formal instead receives the admitted reference and can alias its target. Omitting either actual retains the existing instance or pointer value.

CODE contains reached local declarations and calls, not definitions of lexically nested functions. Methods are described in DATA. A normal non-dynamic CODE local belongs to that activation and its nested control blocks; shared DATA does not publish it or turn another call into its closure. Explicit value, object-reference and admitted address transfer keep their own contracts. Changing a referenced object differs from rebinding the caller's variable, and taking an address extends no lifetime.

Explicitly retained raw source occurrences and associated declaration/body arguments keep the live source context required by their contracts. This is a specific way of passing a region for later consumption, not implicit lookup into unrelated CODE activations. It cannot revive an ended activation. Once the owning DATA activation ends, a later call creates new places from ordinary sources; keeping a CODE reference alone neither captures nor prolongs the old frame. Explicit partial, copy and merge retain only what their own contracts state.

<a id="publication"></a>
### 17.3. Dynamic inputs and working state

A call works with places: locations that hold a value, its type, and its initialization state. The place used by a name depends on where the name is declared and how the call receives it. Keep three locations in view:

- The **source-graph record** describes a declaration or contains its stored value.
- An **own place** belongs to the current CODE activation or to its active DATA frame.
- A **transparent caller binding** refers to an existing place in the caller's context.

Writing an own place changes that place. Writing through a transparent binding changes the selected caller place immediately. Writing an explicit graph path changes the graph. These operations remain distinct even when all three places were originally associated with the same source name.

Primitive actuals supply their values. An Array DATA field has its own construction contract; a later Array actual copies elements into that field's existing storage. A compatible pointer formal provides reference transport. Qualified immutable values retain the identity rules explained in [qualification](#qualification).

<a id="binding-places"></a>
<a id="dynamic-lexical-overlay"></a>
#### 17.3.1. When a name may come from the caller

Ordinary unmarked names use their lexical declarations. A receiving declaration marked `dynamic` additionally permits lookup in the caller's available namespace. A namespace is the set of places available to an execution; it is not a second copy of the source graph.

| Declaration | Meaning |
| --- | --- |
| `dynamic: int: x` | Declare an `int` place and permit contextual filling or binding. |
| `dynamic: x` | Declare a place whose actual type comes from the received value, with contextual filling or binding. |
| `dynamic: x y` | Apply the receiving declaration to each written name. |

The declaration without a written type is still a complete declaration. In the selected body's DATA it occupies an ordinary argument position. In reached CODE it introduces an own local. In a more distant lexical ancestor it can be an external declaration for the current call. Its position, rather than the presence of `int`, determines ownership.

For reading or filling, only the receiving declaration needs `dynamic`. The supplying caller field may be ordinary. Direct dynamic writing to a selected caller place additionally requires `dynamic` on that source declaration and the write permission that an equivalent lexical access would need.

An actual value retains its real type `T`. A hidden native address used to transport a place does not make the source-level variable an `@T`. Reading `x`, assigning `x := value`, and taking `@x` all refer to the same selected logical place.

The graph keeps the written modifier records. A field wrapped by `dynamic:` is reached through that record, for example `S\dynamic\x`. Explicit paths, `node\x`, reference paths, and indexing keep their direct meanings; contextual lookup does not rewrite those paths or change physical parents.

<a id="binding-omitted-actual"></a>
<a id="binding-autofill"></a>
#### 17.3.2. Filling an own place

An applicable active lexical DATA place is retained first: an empty source-graph declaration does not cancel that binding. For a new own place with no such source, sources are used in this order:

1. An explicit admitted actual.
2. Its established DATA value, ready default, or retained initializer description.
3. A matching caller value, when the place is otherwise unfilled and its receiving declaration permits dynamic lookup.
4. Its ordinary unresolved or uninitialized state.

A computed initializer is an available source even before it runs. An explicit zero is a value; omission and an explicit `nil` are different. A computed-type place must obtain its actual type through the ordinary declaration rules before typed use; the runtime does not invent a type or an initial zero.

An active DATA frame is reused under the [shared-DATA rule](#retained-data-frame). A supplied actual updates its established place after admission. Omission keeps the current value or description. Repeating a call does not restore the original graph default, and dynamic filling does not overwrite an already established DATA value.

```lmx
Caller:
    run:
        int: x 5
        Callee\work()

Callee:
    dynamic: int: x
    work:
        x := 9
```

Here `work` receives 5 in its own input place, then changes that place to 9. The caller's local remains 5. With plain `int: x`, the caller does not fill the input implicitly. With `dynamic: int: x 7`, the own default takes priority; an explicit actual can replace it.

The same mechanism can supply a value without an explicit actual. An active lexical DATA value needs no `dynamic` modifier. A value from another caller namespace needs receiving-side dynamic permission. For example, the graph may still contain an uninitialized `int: value`, while the active frame already holds 7 after `value := 7`. An allowed binding reads that frame value. It does not publish 7 into the graph or make a previously uninitialized graph record writable.

Input `required` demands a fresh explicit actual on every call before CODE, regardless of available defaults or bindings. Ordinary inputs need no repeated explicit supply where the same admitted lexical DATA place is already available.

<a id="binding-caller-place"></a>
#### 17.3.3. Referring to the caller's actual place

A declaration in a lexical ancestor above the selected body's actual DATA can remain external to the call. If that declaration permits dynamic lookup, it can select an available caller place directly.

```lmx
Context:
    dynamic: int: x
    Worker:
        work:
            x := 9

Caller:
    run:
        dynamic: int: x 5
        Context\Worker\work()
```

The DATA of `work` is `Worker`; the declaration of `x` is farther out, in `Context`. The dynamic binding therefore selects the caller's existing `x`. Its source declaration also permits dynamic writing, so the assignment changes that place to 9 under ordinary admission and write rules.

If the caller declares plain `int: x 5`, the selected place can still be read, but a direct dynamic write is refused. The lookup keeps that nearest place: it does not search farther for a writable name or turn the binding into a private copy. Moving the receiving declaration into `Worker` or `work` instead makes it an own input or local, with the filling behavior of the previous section.

`@x` addresses the selected caller cell. Other aliases and nested calls observe admitted writes immediately, including a change from uninitialized to initialized state. Reassigning a reference variable changes its cell; the referenced target retains its own constraints. Taking an address never extends the place's lifetime.

<a id="binding-fallback"></a>
<a id="binding-chain"></a>
#### 17.3.4. Fallback and intermediate calls

For a dynamically enabled external name, the nearest available current caller place has priority, followed by available inherited caller context, then the lexical source. Missing write permission does not alter that order.

Lexical fallback first preserves an applicable active outer DATA owner and its established place. Where no active owner supplies the place, the activation retains its own value or computed description from the ordinary source. A bare assignment changes that working place. A retained reference continues to address the same target; it does not deep-copy the target.

In a chain `A → B → C`, B needs no forwarding declaration for a name it does not consume. C can use the available caller context according to C's receiving declaration. If B has consumed the name, its actual place matters: B may own a copy, or may already transparently refer to A's place. A later binding preserves that ownership. Writing B's own copy changes B; writing an admitted alias of A changes A.

The selected binding remains stable within its scope. Replacing the source graph field later does not silently select a new binding. Selecting a computed description does not execute it eagerly. The interpreter reaches declarations and branches in execution order; a missing source fails when its use is reached. Native bridges preserve the same program caller and do not introduce service-local variables as a new language context.

`independent` cuts an external lexical parent according to its own contract. It does not add dynamic declarations. Copying and merging preserve the applicable declaration policy and real parent relationships. Each consumer determines its own contextual lookup; an intermediate call cannot invent another place's write permission.

<a id="dynamic-binding"></a>
#### 17.3.5. Computed types and execution modes

`dynamic: x` receives its actual type from the `type` component of the incoming `{type value}`. The operation using x supplies the requirement against which that value must be admitted. This is one formal position when used in DATA. There is no separate non-dynamic declaration form with an omitted computed type; explicitly typed variables can still hold computed values and use generic type expressions.

The `sys` methods provide the two transfers—receiving a value into x and passing x to another place—and the operations on the value. Their execution follows the language level:

| Context | Behavior |
| --- | --- |
| Translation | Available facts may establish an incompatibility and reject the use before execution. |
| Interpreted L2 or L3 | The checked method wrapper reads the actual type and applies directed `satisfies` for the destination or operation. Its declared failure occurs if admission fails. |
| Native L3 | The same checked wrappers and failures apply; an established match may be reused within its valid scope. |
| Native L2 | The method core uses the actual value type to select its representation and perform the operation. Its automatic wrapper checks and associated failures are omitted. |

`dynamic: int: x` instead retains the ordinary declared `int` requirement.

```lmx
Library:
    int: x 10
    Reader:
        return: int
        lexical:
            return: x
        fromCaller:
            dynamic: x
            return: x

Run:
    return: int
    run:
        int: x 21
        return: Library\Reader\lexical() + Library\Reader\fromCaller()
```

The lexical read contributes 10; the dynamically declared local receives the caller's 21. The sum is 31. The caller needs no modifier for supplying a read. An explicit `Library\x` still selects the lexical graph field.

<a id="dynamic-write-permission"></a>
<a id="private-binding"></a>
<a id="private-without-marked-graph"></a>
#### 17.3.6. Read and write permissions

| Receiving declaration | Selected caller source | Reading or own-place filling | Direct dynamic write |
| --- | --- | --- | --- |
| Unmarked | Any | Uses ordinary lexical/own sources. | No dynamic caller place is selected. |
| `dynamic` | Unmarked | Allowed under ordinary admission. | Refused. |
| `dynamic` | `dynamic` | Allowed under ordinary admission. | Allowed where the corresponding lexical write is allowed. |

`const`, `immutable`, initialization, access, and lifetime conditions continue to apply to the actual binding or target. An own copy can be changed under its own rules, regardless of the source declaration's dynamic-write permission. Explicit graph paths and explicitly passed references use their ordinary write contracts. A direct write to a physical graph value place keeps its type and follows the graph-write rules; it is distinct from assigning a protected execution binding.

<a id="shadowing-levels"></a>
<a id="inline-declaration-control"></a>
#### 17.3.7. Declaration scope

When preparing a call's DATA or compiling or executing its CODE, two distinct declarations of the same variable at one lexical level are forbidden. The pure graph may store any repeated Structures and literals, including named fields of different kinds. Use assignment to update an existing place. An inner declaration creates a new place and shadows the outer one; after leaving the inner level, the outer place is visible again. A future declaration is not hoisted before its source position.

Repeated execution of one source declaration—in a loop, another activation, or an accepted declaration form—is ordinary execution, not a duplicate declaration. Its initializer and DATA reuse retain their normal timing.

Repeated named fields of any kind remain separate graph occurrences. Select one with `struct\[index]field`, where index is any expression returning `size_t`. For example, `S\[1]func()` calls the second field named func if its value is callable. A stored occurrence and a variable of an execution frame are different things.

```lmx
Worker:
    work:
        int: x 5
        if: x = 5
            int: missing
            int: seen missing
```

The name missing has no available lexical or permitted dynamic source in this example. Its new place retains the distinct `uninit:int` type; ordinary int admission rejects consumption when initializing seen. `int: missing 9` permits the use and leaves outer x at 5. This does not assert that an empty graph declaration cancels binding to an initialized active DATA place; the [frame-value example](../docs/spec/examples/dynamic_binding/008_frame_value_binding.lm3) shows such a read without an explicit actual.

<a id="binding-decisions"></a>
<a id="binding-observations"></a>
#### 17.3.8. Reading the result of a binding

The following cases summarize which value and address an expression observes.

| Situation | Result |
| --- | --- |
| Empty dynamic own input receives caller x = 5, then writes 9 | Own x is 9; caller x is 5. |
| External dynamic name selects a dynamically writable caller x | An admitted write changes that caller cell immediately. |
| Fallback retains an own working value | A bare write changes the working value; the graph source remains separate. |
| `@x` in these cases | Addresses the own place or the selected caller place respectively. |
| Caller source is unmarked but the method is dynamic | Reading and own filling are allowed; direct dynamic writing is refused. |
| Near source is unmarked and a farther source is dynamic | The nearer source remains selected. |
| Own input has a default or an explicit actual | That source wins before contextual filling. |
| Inner declaration shadows a dynamic outer declaration | The inner declaration determines its own policy. |
| Unused computed default, or default replaced by an actual | It is not executed by an entry-wide pass. |
| Reference reassignment through a transparent binding | Changes the selected reference cell, subject to its write contract. |
| A nested call or cleanup observes an admitted transparent write | It sees the change immediately. |

A call selects one target, applies Expression grouping and performs each needed evaluation once. Lmx values follow the same rules. Hidden binding does not select the target or signature. A named signature compares ordered input and result requirements; a structural model supplies field names and types, from which Consumer selects the fields it uses.

<a id="own-default-root-example"></a>
#### 17.3.9. Two bodies sharing DATA

This fragment defines callable bodies as data. An already running program or handler can call `Main()`; the name itself has no startup role.

```lmx
int: seen 0
int: x 5
C:
    node\seen := x
Main:
    x := 9
    C()
```

Both bodies have the same actual parent. Main changes the active DATA x to 9, leaving the written graph default at 5. C reuses that active frame, so its explicit graph write stores 9 in `seen`. `C(x := 12)` would update the shared DATA x to 12 after ordinary admission, and Main would observe 12 on return. Neither return nor omission restores an old value.

An explicit `node\x` write instead changes the source graph slot. A later independent execution, after the active DATA frame has ended, starts from its ordinary current sources. A root declaration alone creates no permanent process-global frame.

<a id="required-receiver"></a>
#### 17.3.10. An explicit actual on every call: `required`

`required` requires **an explicitly supplied actual for the corresponding input on every call**. A DATA value or computed initializer, a retained active-frame value, lexical binding, dynamic filling, and a preceding assignment do not substitute for that supply. It constrains the origin of an input in this call; it is not an initialization or truthiness check on the current value. Explicit zero satisfies the supply requirement; ordinary type and value admission still applies separately.

On an input DATA declaration, `required` is checked during the ordinary mapping of actuals to the selected target's inputs, before CODE runs. Explicit positional and named supply are equivalent. An absent actual rejects the call even when a ready default or an initialized shared DATA place exists. Every call checks its own supply afresh: an actual from a previous, nested, or suspended call does not count for the current call. DATA reuse preserves values by the ordinary rules, without turning a previous supply into the new call's actual. This check neither executes initializers nor searches for a source that could rescue an omitted required actual.

In reached CODE, `required: a` checks the same fact of explicit supply for the **current call's input**, resolved by ordinary visibility, when that line is reached. It does not check the actual of the service call to `required` itself. An assignment, reading a default, or permitted binding before this line does not substitute for supply. An omitted position fails even when its current value is initialized. An own CODE local receives no input actual of this call: its declaration, initializer, or assignment cannot satisfy `required`. Consequently `required` is not used as a local value-readiness check; there is no separate local-requiredness mode. Ordinary type admission detects invalid consumption of `uninit:T`.

The forms `required: int: a`, `required: a`, and `required: a b` retain ordinary method composition and visibility. A DATA mark applies to the corresponding input; in CODE only a reached form is checked. Future local declarations and unreachable branches are not scanned ahead. A marked outer declaration does not impose hidden required actuals on every descendant that reads it as a free name. Forwarding through an ordinary adapter also follows actual supply at each call boundary; an adapter promising to preserve its source callable's contract does not replace an absent user actual with an invented value.

```lmx
F:
    required: int: a 5
    return: int
    f:
        return: a

G:
    int: a 5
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

Ordinary unmarked inputs remain optional. They can use explicit actuals, their own data, retained lexical places, and permitted dynamic binding. Source-graph `uninit:T` does not prove that the active frame place has no value. If no admitted value exists, consuming the distinct type `uninit:T` where T is required is rejected by ordinary type checking; blanket `required` marks are unnecessary. The common L2/L3 execution and diagnostic rules remain unchanged: this clarification adds neither a separate failure channel nor implicit checks to native L2.


<a id="call-frame-20261115"></a>
<a id="path-reads-no-execution"></a>
<a id="computed-field-address"></a>
#### 17.3.11. Initializers, names, and explicit paths

Call entry supplies arguments to the selected DATA places. It has no separate pass that executes every initializer or gathers future CODE locals. The first reached CODE instruction executes first. If `mark()` is followed on the next line at the same level by `int: y makeValue()`, `mark()` precedes `makeValue()`.

A ready primitive declaration is already a typed value record. A computed declaration retains its written expression. An unused computed input does not execute. When an own computed place is first demanded by a bare name—or by `@x`—its written expression obtains the value for that logical place. Subsequent reads use its current value. This local state remains separate from the graph.

Explicit paths inspect the written record. Given `int: field 5`, `D\field` yields the stored int value. Given `int: field f()`, the graph retains the `int` Structure with its fields: `D\int` returns that record and does not call f. Likewise, `D\S` for `S: merge: A B` reads the written Structure without performing merge. Evaluating a path's base, index, occurrence, or slice bounds remains ordinary expression work; it does not execute the selected record.

Taking `@x` for computed input `int: x next()` obtains x's value and addresses its local int cell. Taking `(@D\int)` addresses the graph declaration record itself. Both follow ordinary lifetimes.

A computed callable place illustrates the distinction. With `@: fptr getFuncPtr()`, a reached `fptr("hello world")` first obtains the callable from `getFuncPtr()`, then invokes it. `fptr := 0` changes the namespace place. The source declaration is a Structure without a ready value payload, so writing into it as though it were a pointer leaf is rejected. A pointer declared with a ready value, such as `@: fptr @target`, has a pointer value place to which an admitted null address can be assigned while keeping its type.

Positional actuals and explicit outer names map to receiving places by the common call rules. A declaration-form actual stays the accepted Structure assigned to its mapped position; its internal name does not replace a same-named formal. Its later execution uses the established receiving places and normal reached-initializer timing.

<a id="binding-executors"></a>
#### 17.3.12. Preserving places across native and interpreted calls

All four call combinations—native to native, native to interpreted, interpreted to native, and interpreted to interpreted—preserve the same logical type, owner, initialization state, and write target.

An active DATA place stays shared at any depth where the retained-DATA rule applies. Allocating a temporary copy and restoring or copying it back at return would change observable behavior. CODE locals, in contrast, belong to each invocation. Equal source DATA pointers in independent contexts do not create a shared activation frame.

The mapping of argument names to positions preserves evaluation order. Changing execution modes does not change the caller’s context, the selected places or the meaning of `x`, `x := value` and `@x`.

Types and access restrictions belong to the selected places and elements. Changing execution modes does not extend their lifetimes. A suspended producer retains its bindings; a later caller of `next` does not replace them.

<a id="explicit-compilation"></a>

<a id="system-receivers"></a>
### 17.4. Inspecting and preparing a graph

System operations live under the ordinary group `sys\`; their member names are not globally reserved words. `length` is globally available, and `parent` is ordinary structural navigation. In the following examples S names an available Structure; `@S` passes a reference to the whole object.

| Operation | Purpose |
| --- | --- |
| `sys\check(@S)` | Check names and statically known requirements for the selected calls and the data affecting them. |
| `sys\checkL3(@S)` | Check whether the selected body belongs to L3. |
| `sys\translate(@S)` | Produce L1 text and diagnostics, returned as an ordinary Structure with `l1` and `errors`. |
| `sys\compile(@S)` | Run the requested construction/checking, L1/C generation, build-test, machine-compilation, and registration chain. |
| `sys\toLmx`, `sys\fromLmx` | Serialize current graph state and parse LMX. |
| `sys\endturn()` | Reach the turn boundary under the execution contract. |

Semantic checking follows the calls being compiled and their data requirements. Other graph records remain data. Preliminary `sys\check`, `sys\checkL3` and `sys\translate` do not launch the application, computed initializers or `test`. An actual `satisfies` call runs any `test` and caches the result; preliminary description inspection does not replace it.

Translation produces L1 without installing native code; an error leaves no completed L1 result. Compilation also has a build-test phase after graph construction and L1/C generation, before machine compilation. It interprets the accepted graph and runs the checks required by the build. Failure installs no new native implementation. Compilation is explicit.

Other members include `sys\native`, `sys\storage`, `sys\descriptor`, `sys\capacity`, `sys\resize`, `sys\reserve`, `sys\typeof`, `sys\assert`, `sys\indexof`, `sys\changeParent`, `sys\name`, `sys\priority`, `sys\eval`, and the checked operation/setter methods used for `dynamic: x`. Each uses an ordinary method contract.

### 17.5. Editing a graph and installing machine code

Graph editing, frame state, and native installation have different timing:

| Operation | Immediate effect |
| --- | --- |
| Explicit graph write | Changes the addressed graph. Direct graph reads see that change. |
| Write to an established frame place | Changes that place and its actual aliases. |
| `sys\compile(@S)` | Prepares a native implementation through the compilation and test contract. |
| `sys\endturn()` after successful compilation | Reaches the boundary at which the prepared machine update becomes available to the next entry. |

Graph edits do not refresh already selected frame values or descriptions. They also do not invalidate native entries, track reverse code dependencies, or compile automatically. Before the turn boundary, interpreted and existing native code need not observe an edit at the same time. Guaranteed use of the new native implementation requires explicit successful compilation and the boundary.

The ahead-of-time path is:

1. Construct the pure graph grammatically from supplied source, or use an already supplied graph.
2. Check the calls being compiled and the data affecting them, then generate L1 and C99.
3. Interpret the required build-test methods on the graph being accepted.
4. On success, compile machine code and register its native descriptor.
5. For a runtime update, accept the prepared installation at `endturn`.

Compiling does not launch the application's entry. Tests follow their ordinary method and call contracts; this is not a recursive search that executes every DATA `test`. A failed test stops machine installation but does not roll back effects of already executed test code. When isolation is needed, the test constructs or copies the data it needs explicitly.

A runtime backend such as SLJIT follows the corresponding contract—graph preparation, interpreted tests, machine compilation and registration, then the boundary—without requiring C text or an external C compiler. `sys\translate(@S)` has its separate result contract: L1 text and diagnostics. It does not become a hidden consequence of calling or editing a Structure.

A native descriptor is an ordinary Structure describing machine variants/signatures, module and entry references, and any generated L1/C paths. An arena service table maps Structure addresses to those descriptors. `sys\native(@S)` reads that mapping without executing S. The table is LMX data; the compiler does not add a native field to the compiled Structure's parent/length/storage header.

A dynamic call uses a suitable registered variant or the interpreter. A known direct C call is part of its compiled caller. Recompiling only the callee does not rewrite that older caller; explicitly compile a common unit containing the needed callers and targets. Existing machine activations, including their cleanups, finish before their code is released.

<a id="direct-access-cache"></a>
<a id="flush-receiver-contract"></a>
<a id="activation-history"></a>
### 17.6. Visibility of writes and activation lifetime

Aliases of one runtime place see its sequential writes. Paths selecting one graph cell see its current content. Two distinct graph slots that once contained the same pointer remain distinct writable slots: replacing one does not retarget the other.

Neither DATA nor CODE frame values are automatically published into the graph. Transparent writes already change the caller's actual place and need no copy-out. Only explicit graph operations change the graph. Message publication and exposing a constructed result have their own contracts.

Recursive calls have separate CODE locals, while applicable retained DATA places and their addresses remain shared. Array actuals copy into retained Array storage; pointer actuals update the pointer place. `return`, `throw`, `finally`, `retry` and `yield` add no write-back. Explicit references retain their actual targets and ordinary lifetimes.

<a id="endturn-receiver"></a>
### 17.7. Ending the current turn

`sys\endturn()` exits to the current turn's ordinary boundary. It propagates through nested calls and runs their registered cleanups. An ordinary `catch` does not intercept this system exit. The call does not return to its site and stores no continuation to resume there.

After cleanup, normal end-of-turn processing runs. This method does not itself change `running` or `success` or declare the Message completed. If another turn is scheduled, it begins at the ordinary entry. After successful explicit compilation, that next entry uses the prepared machine update; `endturn` by itself neither detects edits nor starts checks or compilation.

### 17.8. One graph and the lifetime of working state

Execution reads the program's single graph and creates working state: local values, bindings, registers and temporary traversal maps. A namespace relates working places and references to the existing graph. Graph data remain in their storage, while working state has the lifetime of its activations. New values are created at the program's explicit request, including through construction, `copy` and `merge`.
