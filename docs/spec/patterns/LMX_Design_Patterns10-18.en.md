# Design patterns in Lingvamyxa: 10–18

Each section illustrates a way to organize a program. Follow the calls and compare the result with the number in the table. The link beside each heading lets you compare solutions in eight languages.

## Reading the examples

Each example is an independent program. Its external invocation is shown beside the result. First locate the structure holding the data, then follow how its methods read and change those fields.

A method's parent structure is its DATA; the method body is CODE. DATA contains shared fields and the `return` description. CODE locals belong to an individual call. The [binding rules](../LMX_semantics.en.md#retained-data-frame) explain how long shared data remains available.

A reference allows an action to be selected while the program runs. `@: selected := @twice` stores the method, `selected := @thrice` changes the choice, and `selected(...)` invokes it. [References and signatures](../LMX_semantics.en.md#fn-signature).

Indentation establishes nesting. A blank line closes the open ordinary blocks to the root; `---` can explicitly end an inner structure while its enclosing structure continues. Blank lines in the listings therefore have meaning. [Block boundaries](../LMX_grammar.en.md#levels).

The remaining techniques are explained beside the examples that use them.

## Comparison table

[Excel with formulas](LMX_Comparison_10-18.xlsx) · [PDF](LMX_Comparison_10-18.pdf)

The main metric counts non-whitespace characters in each complete displayed program, including declarations, imports, necessary wrappers and demo. External invocation, main, printing, test harnesses and runtime code are excluded. Identifiers are not normalized; Python omits optional type annotations. Ratios are calculated from language totals, not averaged across patterns.

| Pattern | LMX | Python | Java | C++ | C# | TypeScript | Go | Rust |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| State | 222 | 250 | 326 | 307 | 267 | 283 | 325 | 340 |
| Chain of Responsibility | 296 | 297 | 549 | 361 | 461 | 437 | 441 | 434 |
| Composite | 311 | 295 | 480 | 453 | 469 | 499 | 312 | 379 |
| Proxy | 183 | 181 | 346 | 209 | 274 | 256 | 217 | 220 |
| Facade | 155 | 204 | 274 | 236 | 286 | 316 | 244 | 235 |
| Builder | 382 | 499 | 574 | 436 | 581 | 514 | 543 | 565 |
| Prototype | 187 | 209 | 280 | 165 | 273 | 219 | 199 | 225 |
| Memento | 345 | 396 | 460 | 381 | 450 | 440 | 450 | 456 |
| Bridge | 313 | 320 | 645 | 399 | 487 | 490 | 413 | 425 |
| **Total** | **2394** | **2651** | **3934** | **2947** | **3548** | **3454** | **3144** | **3279** |
| **Total / LMX** | 1.000× | 1.107× | 1.643× | 1.231× | 1.482× | 1.443× | 1.313× | 1.370× |

## 10. State

In State, the current state determines the next action of an object.

The `state` field of `machine` initially points to `closed`. Each `demo` creates its own machine `m`. The `closed` method selects `opened` and returns 0. The `opened` method selects `closed` and returns 1. Three calls produce 0, 1 and 0.

[Compare eight solutions](10_state_comparison.en.md)

The current state chooses the behavior of the next call.

```lmx
machine:
    return: int
    closed:
        node\lmx\state := @opened
        return: 0
    opened:
        node\lmx\state := @closed
        return: 1
    lmx: state := @closed
    demo:
        @: m := (merge(@machine, ()))
        int: result := m\lmx\state()
        result += m\lmx\state()
        result += m\lmx\state()
        return: result
```
**Invocation:** `machine\demo()`. **Expected result: 1.**

`merge` copies the machine graph and remaps its `parent` links. A write to `node\lmx\state` therefore changes the field that the next `m\lmx\state()` reads. Empty parentheses call the selected method without arguments. After the third call `m` points to `opened` and the `machine` prototype still points to `closed`.

`import` uses the source declarations and `copy` transfers the addresses held in source slots. Both retain the original parent of the method. This example requires an independent instance for each run.

**LMX: 222** non-whitespace characters. [Eight-language comparison](10_state_comparison.md).

[Refactoring.Guru — State in Python, conceptual example](https://refactoring.guru/design-patterns/state/python/example)

## 11. Chain of Responsibility

Chain of Responsibility passes a request along a sequence of handlers until one accepts it.

`negative` returns 1 for a negative number and `even` returns 2 for an even one. Zero passes the request on. The inputs −2, 4 and 3 yield 1, 2 and 0. With `even` first, −2 yields 2.

[Compare eight solutions](11_chain_of_responsibility_comparison.en.md)

Two replaceable handlers: the second receives a request only if the first declines.

```lmx
chain:
    int: value
    @: first := @negative, second := @even
    return: int
    negative:
        return: value < 0
    even:
        return: 2 * (value % 2 = 0)
    dispatch:
        int: result := first(value)
        if: result
            return: result
        return: second(value)
    demo:
        int: result := dispatch(-2)
        result += dispatch(4)
        result += dispatch(3)
        result += dispatch(-2, @even, @negative)
        return: result
```
**Invocation:** `chain\demo()`. **Expected result: 5.**

With the default order, requests -2, 4, 3 yield 1, 2, 0. An explicit reverse order yields 2 for the same -2. Their sum is 5. Once the first handler accepts a request, the second is not invoked.

A minimal chain of exactly two configurable handlers. The first accepting handler ends processing; if both decline, the result is 0. Arbitrary chain length, an empty chain and asynchronous handlers are outside this scenario.

**LMX: 296** non-whitespace characters. [Eight-language comparison](11_chain_of_responsibility_comparison.md).

[Refactoring.Guru — Chain of Responsibility in Python, conceptual example](https://refactoring.guru/design-patterns/chain-of-responsibility/python/example)

## 12. Composite

Composite lets a caller treat an individual item and a group of items alike.

A `Leaf` returns its number. A `Pair` calls `total` on both children and adds their answers. The inner pair contributes 3 + 5 and the outer pair adds 2.

[Compare eight solutions](12_composite_comparison.en.md)

A leaf and a binary composition expose the same total operation; Pair recursively adds its children’s results.

```lmx
Leaf:
    int: value
    return: int
    total:
        return: value

Pair:
    @:
        left
        right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @:
            a := derive(@Leaf, (int: value := 2))
            b := derive(@Leaf, (int: value := 3))
            c := derive(@Leaf, (int: value := 5))
            inner := derive(@Pair, (@: left := b, right := c))
            tree := derive(@Pair, (@: left := a, right := inner))
        return: tree\total()
```
Each derive applies the same structural construction as the former collected merge: it takes the model and overlay, producing one object for the corresponding reference variable. The core implementation is disclosed alongside the receiver sources; all original fields and construction values remain present.

**Invocation:** `Pair\demo()`. **Expected result: 10.**

Leaves a=2, b=3, c=5 are created; inner pairs b with c, and tree pairs a with inner. inner.total yields 8 and tree.total yields 10. The same operation works for further nesting of Pair.

A finite acyclic binary tree: every internal node has exactly two children and depth is arbitrary. LMX merge copies the used graph and redirects references, rather than sharing mutable a/b/c objects. Other versions use references or borrows. The comparison covers construction and reading without later leaf changes; copying costs and tree-editing semantics are not equated.

**LMX: 311** non-whitespace characters. [Eight-language comparison](12_composite_comparison.md).

[Refactoring.Guru — Composite in Python, conceptual example](https://refactoring.guru/design-patterns/composite/python/example)

### Procedural equivalent — excluded from counts

<!-- uncounted-code: procedural-lmx -->
```lmx
Leaf:
    int: value
    return: int
    total:
        return: value

Pair:
    @: left right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @:
            a := (merge(@Leaf, (int: value := 2)))
            b := (merge(@Leaf, (int: value := 3)))
            c := (merge(@Leaf, (int: value := 5)))
            inner := (merge(@Pair, (@: left := b, right := c)))
            tree := (merge(@Pair, (@: left := a, right := inner)))
        return: tree\total()
```
## 13. Proxy

A proxy accepts the same requests as the underlying operation and decides which to forward.

`proxy` rejects −3 and returns 0. It forwards 7 to `real`, which doubles it to 14. Now `request` points directly to `real`, so a second call with −3 gives −6.

[Compare eight solutions](13_proxy_comparison.en.md)

The proxy and service share one interface. The proxy rejects a negative request and delegates an admitted one.

```lmx
requests:
    int: value
    return: int
    real:
        return: value * 2
    proxy:
        if: value < 0
            return: 0
        return: real()
    demo:
        @: request := @proxy
        int: total := request(-3)
        total += request(7)
        request := @real
        return: total + request(-3)
```
**Invocation:** `requests\demo()`. **Expected result: 8.**

Through proxy, request(-3) returns 0 without calling real. request(7) delegates and returns 14. After request is replaced by real, the same negative request returns −6. The demo totals 0 + 14 − 6 = 8.

This is a minimal protection proxy with a fixed service and a numeric admission rule. It preserves rejection and delegation; authentication, caching and a general proxy constructor are outside the scenario. The example defines the policy, not the language.

**LMX: 183** non-whitespace characters. [Eight-language comparison](13_proxy_comparison.md).

[Refactoring.Guru — Proxy in Python, conceptual example](https://refactoring.guru/design-patterns/proxy/python/example)

## 14. Facade

A facade brings several operations together behind a single call.

`quote(3 10 2 1)` sets all four inputs. The calls `subtotal()` and `fee()` share its DATA declarations and start with the values from the active frame. The items cost 3 × 10 = 30 and shipping costs 2 × 2 + 1 × 5 = 9.

[Compare eight solutions](14_facade_comparison.en.md)

An order quote combines product pricing and shipping; the client calls one quote operation.

```lmx
checkout:
    int:
        quantity
        price
        weight
        zone
    return: int
    subtotal:
        return: quantity * price
    fee:
        return: weight * 2 + zone * 5
    quote:
        return: subtotal() + fee()
    demo:
        return: quote(3 10 2 1)
```
**Invocation:** `checkout\demo()`. **Expected result: 39.**

quote(3 10 2 1) obtains subtotal = 30 and fee = 9, then returns 39. The additional case quote(1 8 3 2) returns 24.

The facade coordinates two independently callable operations for product pricing and shipping. They need no separate namespace or class to remain separate operations: as in Python, they share one group. Payment, inventory transactions and rounding rules are outside the task.

**LMX: 155** non-whitespace characters. [Eight-language comparison](14_facade_comparison.md).

[Refactoring.Guru — Facade in Python, conceptual example](https://refactoring.guru/design-patterns/facade/python/example)

## 15. Builder

Builder lets a caller specify the properties of an object in stages.

Set the width to 3 and height to 4. `finish` produces a rectangle of area 12. Use the same builder to create a second rectangle with sides 5 and 2. Its area is 10.

[Compare eight solutions](15_builder_comparison.en.md)

Stepwise rectangle construction that returns an independent finished product.

```lmx
Rectangle:
    int:
        width := 0
        height := 0
    return: int
    area:
        return: width * height
    builder:
        int: value
        return: Rectangle
        set_width:
            Rectangle\int\width := value
        set_height:
            Rectangle\int\height := value
        finish:
            return: (merge(@Rectangle, ()))
    ---
    demo:
        builder\set_width(3)
        builder\set_height(4)
        @: first := builder\finish()
        builder\set_width(5)
        builder\set_height(2)
        @: second := builder\finish()
        return: first\area() + second\area()
```
**Invocation:** `Rectangle\demo()`. **Expected result: 22.**

After the first two steps, first has dimensions 3 and 4. Updating the workpiece to 5 and 2 does not change first: finish creates a separate graph. The areas are 12 and 10. Every demo sets both dimensions before its first finish, so repeated runs also return 22.

One product type, two steps, builder reuse and independent results. A separate Director and multiple product representations are outside the example. Dimensions are ordinary integers; geometric validation is not added in any language.

**LMX: 382** non-whitespace characters. [Eight-language comparison](15_builder_comparison.md).

[Refactoring.Guru — Builder](https://refactoring.guru/design-patterns/builder) · [Refactoring.Guru — Builder in Python](https://refactoring.guru/design-patterns/builder/python/example)

## 16. Prototype

A prototype provides the starting values for a new object.

`score` computes `10 * x + y`. First `bindFields` binds it to the point (7, 4). Using that point as a prototype, we change only `y` to 9. The scores are 74 and 79.

[Compare eight solutions](16_prototype_comparison.en.md)

Copy an already configured instance, preserving its behavior and independent fields.

<!-- counted-lmx: primary -->
```lmx
Point:
    int:
        x := 3
        y := 4
    return: int
    score:
        return: x * 10 + y
    demo:
        throws: ReceiverParent
        @:
            original := bindFields(@Point\score, (int: x := 7))
            replica := bindFields(original, (int: y := 9))
        return: original() + replica()
```
**Invocation:** `Point\demo()`. **Expected result: 153.**

The DATA of original contains (7,4), while replica owns (7,9). The references now denote the copied score methods; their actual owners are parent(original) and parent(replica). bindFields clones the real DATA and overlays defaults while retaining its method, so the second copy still comes from the configured first instance. Intermediate states before the old explicit x/y writes were not observed. No closure over a completed activation is introduced.

One concrete type with two scalar fields is cloned. The example does not compare deep copying of nested mutable objects, external resources or arbitrary subtype hierarchies. copy has a broader graph contract; this comparison exercises only the scenario shared by all programs.

**LMX: 187** non-whitespace characters. [Eight-language comparison](16_prototype_comparison.md).

[Refactoring.Guru — Prototype](https://refactoring.guru/design-patterns/prototype) · [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)

### Previous procedural LMX — excluded from character counts

<!-- uncounted-lmx: procedural -->
```lmx
Point:
    int: x := 3, y := 4
    return: int
    score:
        return: x * 10 + y
    demo:
        @: original := (merge(@Point, ()))
        original := parent(original\score)
        original\int\x := 7
        @: replica := (merge(original, ()))
        replica := parent(replica\score)
        replica\int\y := 9
        return: original\score() + replica\score()
```
The complete bindFields/composeData implementation and its separate cost appear in the [Prototype comparison](16_prototype_comparison.md). The main client uses 180 characters rather than 226, including required throws; the shared core implementation cost is displayed separately.

## 17. Memento

A memento stores an object’s state so the object can restore it later.

The editor saves snapshots at 5 and 9, then changes the value to 13. We restore the first and then the second snapshot. To show both readings, we put the first in the tens place and the second in the units place.

[Compare eight solutions](17_memento_comparison.en.md)

The state owner creates two snapshots and restores them when the caretaker requests it.

```lmx
Editor:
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
        return: Editor
        save:
            return: (merge(@Editor, ()))
        restore:
            Editor\int\state := snapshot\int\state
    ---
    demo:
        set(5)
        @: first := history\save()
        set(9)
        @: second := history\save()
        set(13)
        history\restore(first)
        int: low := read()
        history\restore(second)
        return: low * 10 + read()
```
**Invocation:** `Editor\demo()`. **Expected result: 59.**

The first save captures 5 and the second captures 9. set(13) changes only the current Editor. restore(first) restores 5, retained in low; restore(second) restores 9. The result is 5×10+9. The caretaker uses only save, restore and the current object’s ordinary read operation.

This is a minimal Memento with a cooperative API contract: the caretaker neither reads nor changes snapshot internals. Protection against deliberate access, snapshot immutability, owner validation and history limits are not claimed for any version. State consists of one number; no external resources are copied.

**LMX: 345** non-whitespace characters. [Eight-language comparison](17_memento_comparison.md).

[Refactoring.Guru — Memento](https://refactoring.guru/design-patterns/memento) · [Refactoring.Guru — Memento in Python](https://refactoring.guru/design-patterns/memento/python/example)

## 18. Bridge

Bridge lets a caller choose a control and a device independently.

`basic` passes level 4 unchanged and `boost` raises it to 5. The radio doubles the level and the speaker triples it. The four combinations produce 8, 12, 15 and 10.

[Compare eight solutions](18_bridge_comparison.en.md)

Two controls combine with two device implementations. The control and device can change independently.

```lmx
bridge:
    int: level
    @: output
    return: int
    radio:
        return: level * 2
    speaker:
        return: level * 3
    basic:
        return: output(level)
    boost:
        return: output(level + 1)
    demo:
        @: control := @basic
        output := @radio
        int: total := control(4 output)
        output := @speaker
        total += control(4 output)
        control := @boost
        total += control(4 output)
        output := @radio
        return: total + control(4 output)
```
**Invocation:** `bridge\demo()`. **Expected result: 45.**

At level = 4, basic/radio returns 8, basic/speaker 12, boost/speaker 15 and boost/radio 10. Their sum is 45. Replacing output does not require replacing control, and vice versa.

This is a functional Bridge: independently varying abstractions and implementations are functions, not mandatory class hierarchies. The demo exercises both axes, rather than only one operation with a replaceable strategy. Returned numbers model device output; no real drivers are implemented.

**LMX: 313** non-whitespace characters. [Eight-language comparison](18_bridge_comparison.md).

[Refactoring.Guru — Bridge in Python, conceptual example](https://refactoring.guru/design-patterns/bridge/python/example)
