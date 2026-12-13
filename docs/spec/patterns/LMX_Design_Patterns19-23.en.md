# Design patterns in Lingvamyxa: 19–23

Each section illustrates a way to organize a program. Follow the calls and compare the result with the number in the table. The link beside each heading lets you compare solutions in eight languages.

## Reading the examples

Each example is an independent program. Its external invocation is shown beside the result. First locate the structure holding the data, then follow how its methods read and change those fields.

A method's parent structure is its DATA; the method body is CODE. DATA contains shared fields and the `return` description. CODE locals belong to an individual call. The [binding rules](../LMX_semantics.en.md#retained-data-frame) explain how long shared data remains available.

A reference allows an action to be selected while the program runs. `@: selected := @twice` stores the method, `selected := @thrice` changes the choice, and `selected(...)` invokes it. [References and signatures](../LMX_semantics.en.md#fn-signature).

Indentation establishes nesting. A blank line closes the open ordinary blocks to the root; `---` can explicitly end an inner structure while its enclosing structure continues. Blank lines in the listings therefore have meaning. [Block boundaries](../LMX_grammar.en.md#levels).

The remaining techniques are explained beside the examples that use them.

## Comparison table

[Excel with formulas](LMX_Comparison_19-23.xlsx) · [PDF](LMX_Comparison_19-23.pdf)

The main metric counts non-whitespace characters in each main application program, including declarations, imports, necessary wrappers and demo. External invocation, main, printing, test harnesses and runtime code are excluded. Identifiers are not normalized; Python omits optional type annotations. Ratios are calculated from language totals, not averaged across patterns. The separate explanatory DATA fragment in Interpreter is excluded; its application-side copy line is counted.

| Language | Total non-whitespace characters, 19–23 | Relative to LMX |
| --- | ---: | ---: |
| LMX | 1366 | 1.00× |
| Python | 1627 | 1.19× |
| Java | 1970 | 1.44× |
| C++ | 1778 | 1.30× |
| C# | 2144 | 1.57× |
| TypeScript | 1957 | 1.43× |
| Go | 1848 | 1.35× |
| Rust | 2165 | 1.58× |

## 19. Singleton

Singleton gives different parts of a program access to one instance.

We request the settings twice, write 7 to `value` through the first reference, then read it through the second.

[Compare eight solutions](19_singleton_comparison.en.md)

One provider repeatedly returns references to the same settings object.

```lmx
Settings:
    int: value := 0
    return: @
    get:
        return: Settings

Demo:
    return: int
    run:
        @: first := Settings\get()
        @: second := Settings\get()
        first\int\value := 7
        return: second\int\value
```
**Invocation:** `Demo\run()`. **Expected result: 7.**

Both get calls return the same Settings. The direct write through first changes its field, so second reads 7. Each demo explicitly writes 7, making repeated runs deterministic. An additional check writes through the second reference and reads through the first.

This scenario provides one object within one serial execution context; in LMX, that context is one `Message`. Repeated requests to the same provider share the object. A caller can still explicitly create or copy other settings. Cross-process uniqueness and concurrent initialization need a separate design.

The Rust comparison uses `thread_local` for the same scope. Cloning `Rc` creates another reference to the settings, while `Cell` permits changes to the numeric field without locking in this serial scenario.

**LMX: 141** non-whitespace characters. [Eight-language comparison](19_singleton_comparison.md).

[Refactoring.Guru — Singleton](https://refactoring.guru/design-patterns/singleton) · [Refactoring.Guru — Singleton in Python](https://refactoring.guru/design-patterns/singleton/python/example)

## 20. Abstract Factory

Abstract Factory creates a family of objects designed to work together.

Each theme needs a button and a frame. `Light` gives them values 1 and 10, while `Dark` gives them 2 and 20. `render` passes the button to the frame from the same theme. The results are 11 and 22.

[Compare eight solutions](20_abstract_factory_comparison.en.md)

One consumer obtains two matching products from the selected factory family.

<!-- counted-lmx: primary -->
```lmx
Button:
    int: value
    return: int
    render:
        return: value

Frame:
    int: value
    @: button
    return: int
    render:
        return: value + button\render()

Light:
    int: theme := 1
    return: @
    button:
        return: derive(@Button, (int: value := theme))
    frame:
        return: derive(@Frame, (int: value := theme * 10))

Dark: merge(@Light, (int: theme := 2))

Client:
    @: factory
    return: int
    render:
        @: button := factory\button()
        @: frame := factory\frame()
        return: frame\render(button := button)
    demo:
        return: render(factory := @Light) + render(factory := @Dark)
```
`derive` creates a product from the chosen prototype and its configuration fields. The button and frame each receive their own `value`; the factory data is used to calculate these values.

**Invocation:** `Client\demo()`. **Expected result: 33.**

Client\render(factory := @Light) obtains button 1 and frame 10; Frame.render calls Button.render and returns 11. The same Client\render(factory := @Dark) obtains 2 and 20 and returns 22. One factory argument selects the family, and both products are created through it. Repeated factory-method calls produce independent products.

The construction process keeps the family consistent: the consumer obtains both products from one factory. Buttons and frames share a representation, and the themes differ in configuration. This design does not prevent a consumer from deliberately mixing products from different factories.

The comparison therefore focuses on selecting a family while the program runs. In C++, two function pointers represent the factory interface and serve the same roles as the LMX methods `button` and `frame`.

**LMX: 433** non-whitespace characters. [Eight-language comparison](20_abstract_factory_comparison.md).

[Refactoring.Guru — Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory) · [Refactoring.Guru — Abstract Factory in Python](https://refactoring.guru/design-patterns/abstract-factory/python/example)

The form below expresses the same construction through `merge`: it combines a prototype with configuration fields and groups the result into one returned product. Both families and their fields remain the same. The comparison file includes the full `derive` definition.

### Procedural equivalent — excluded from the primary count

<!-- uncounted-lmx: alternative -->
```lmx
Button:
    int: value
    return: int
    render:
        return: value

Frame:
    int: value
    @: button
    return: int
    render:
        return: value + button\render()

Light:
    return: @
    button:
        return: (merge(@Button, (int: value := 1)))
    frame:
        return: (merge(@Frame, (int: value := 10)))

Dark:
    return: @
    button:
        return: (merge(@Button, (int: value := 2)))
    frame:
        return: (merge(@Frame, (int: value := 20)))

Client:
    @: factory
    return: int
    render:
        @: button := factory\button()
        @: frame := factory\frame()
        return: frame\render()
    demo:
        return: render(factory := @Light) + render(factory := @Dark)
```
## 21. Flyweight

Flyweight lets many objects share the part of their data that stays the same.

A glyph’s kind determines its width. Key 0 retrieves the same thin glyph of width 2 twice. Key 1 retrieves a wide glyph of width 3. We supply the position separately. `render` computes `10 * width + position`.

[Compare eight solutions](21_flyweight_comparison.en.md)

Repeated requests for a kind return one shared object; each use supplies its own external state.

<!-- counted-lmx: primary -->
```lmx
glyphs:
    int: kind
    return: @
    immutable: thin: int: width := 2
    immutable: thick: int: width := 3
    get:
        if: kind = 0
            return: thin
        return: thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\width * 10 + position
        demo:
            @: first := get(0)
            @: second := get(0)
            @: third := get(1)
            return: render(first 3) + render(second 7) + render(third 1)
```
**Invocation:** `glyphs\drawing\demo()`. **Expected result: 81.**

`first` and `second` refer to the same `thin`; `third` refers to the distinct `thick` object. `render` reads the named `width` field and receives a separate position: `23 + 27 + 31 = 81`. Python uses the same named-field model through `@dataclass(frozen=True)` with `width: int`, replacing the one-element tuple.

`drawing` is nested in `glyphs`, so `get` is lexically visible. The DATA of `render` and `demo` is `drawing`; the DATA of `get` is `glyphs`. There are no blank lines inside the root block. The final `return` is inside `demo` CODE and returns its result; it is not a trailer and needs no closing marker. `render(first 3)` supplies two positional arguments.

`immutable` protects the shared width from changes; a const binding alone does not make its contents immutable. All eight versions use two prebuilt flyweights, without dynamic caching or eviction. The `width` field stands for a potentially larger set of shared properties. This demonstrates state sharing and identity, rather than a measured memory saving. In Go, keeping shared data unchanged remains an API contract.

**LMX: 281**, **Python: 309** non-whitespace characters. [Eight-language comparison](21_flyweight_comparison.md).

[Refactoring.Guru — Flyweight in Python, conceptual example](https://refactoring.guru/design-patterns/flyweight/python/example)

The final return now belongs to demo CODE. Its previous indentation placed it in drawing DATA. The non-whitespace count is unchanged; the old source is preserved below and excluded from counts.

### Previous LMX — excluded from character counts

<!-- uncounted-lmx: procedural -->
```lmx
glyphs:
    int: kind
    return: @
    immutable: thin: int: width := 2
    immutable: thick: int: width := 3
    get:
        if: kind = 0
            return: thin
        return: thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\width * 10 + position
        demo:
            @: first := get(0)
            @: second := get(0)
            @: third := get(1)
        return: render(first 3) + render(second 7) + render(third 1)
```
## 22. Mediator

A mediator coordinates objects that report their actions to it.

The switch turns on and sends event 1. `notify` starts the fan. When the fan stops, event 2 turns the switch off.

[Compare eight solutions](22_mediator_comparison.en.md)

Two components report their actions to a mediator; only the mediator determines the other component’s response.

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

Demo:
    return: int
    run:
        @: room := (merge(@Room, ()))
        room\control\toggle()
        int: first := room\fan\running
        room\fan\stop()
        return: first * 10 + room\control\enabled
```
**Invocation:** `Demo\run()`. **Expected result: 10.**

After toggle, both flags equal 1, so first = 1. Calling stop clears running and makes the mediator clear enabled. The result is 1 × 10 + 0 = 10. The reverse reaction demonstrates coordination in both directions through the mediator.

This synchronous example has two fixed components and two events. Each event identifies its sender, so no general subscriber registry is needed. The mediator’s direct writes do not raise further events and cannot create a notification loop. Rust uses a local mediator closure and Cell for the same links without cyclic ownership. Copying an already wired C++ Room and moving components between mediators are outside the scenario.

**LMX: 355** non-whitespace characters. [Eight-language comparison](22_mediator_comparison.md).

[Refactoring.Guru — Mediator in Python, conceptual example](https://refactoring.guru/design-patterns/mediator/python/example)

## 23. Interpreter

Interpreter defines what an expression means so it can be evaluated with different data.

The `add` operation sums its left and right values. The expression `(n add 3) add n` gives 7 for `n = 2` and 13 for `n = 5`. The example adds these two results.

[Compare eight solutions](23_interpreter_comparison.en.md)

One retained expression, `(x + 3) + x`, is evaluated with two values of its variable. LMX stores it in the graph of `calculate`, where the variable is named `n`; Python retains the same composition in the `tree` closure.

### Application code — included in the count

<!-- counted-code: LMX -->
```lmx
operands:
    copy: sys\OPERANDS_TEMPLATE
    return: int
    add:
        return: \left + \right
    example:
        int: n
        return: int
        calculate:
            return: (n add 3) add n
        demo:
            return: calculate(2) + calculate(5)
```
**Invocation:** `operands\example\demo()`. **Expected result: 20.** The external invocation is excluded from the count.

`calculate(2)` evaluates `(2 + 3) + 2 = 7`; `calculate(5)` evaluates `(5 + 3) + 5 = 13`; `demo` adds the results. Both methods use the nested `example` group as DATA. That group sees `add` lexically, so no separate import is needed. The DATA of `add` itself is `operands`.

The first `lmx` input receives the common operation type. `operatorPriority` separates at most one left input from at most one right input. The supplied sides determine the use, subject to `required`. Only explicit depth adds a final named argument.

A whole group can be an argument: in `(a b) op (c d)`, the operator receives two groups and decides how to read them. Occurrences are selected before their demanded values are evaluated. This also allows an operation to receive a writable place or an unevaluated form. [Operator rules](../EXPRESSION_GROUPING.md).

### Kernel template — explanatory code excluded from the count

<!-- uncounted-code: kernel-reference -->
```lmx
sys:
    OPERANDS_TEMPLATE:
        lmx: T
        @: left
        operatorPriority: "+"
        @: right
        required: left right
```
The template uses general `@` references rather than constraining the arguments to `int`. Inside `sys`, the priority method is available as `priority("+")`. The template supplies no `return`: the concrete result is declared once in the application's `operands` as `return: int`. No repeated DATA declaration needs overriding, and no special copy rule is introduced.

The application count includes the line that uses the template. Its definition belongs to the kernel and is excluded just as Python's and other languages' standard-library internals are excluded. It is shown here to make the origins of `left`, `right`, and the settings visible.

**LMX: 156** non-whitespace characters, **266** characters including whitespace/LF, **12** lines. **Python: 185** non-whitespace characters. LMX is **14.05%** shorter by the primary metric in this pair. [Eight-language comparison](23_interpreter_comparison.md).

[GoF — Interpreter, intent, grammar, participants and sample code (MIT-hosted text)](https://people.csail.mit.edu/addy/pattern/pat5c.htm)
