# Design patterns in Lingvamyxa: 10–18

Each section illustrates a way to organize a program. Follow the calls and compare the result with the number in the table. The link beside each heading lets you compare solutions in eight languages.

## Reading the examples

Each example is an independent program. A callable's DATA is its actual parent. A method need not use every field of the group's DATA. `@: selected method` stores a method reference; `selected()` invokes it. A named `Name :: DATA` requirement is used when a separately declared positional signature is part of the task.

**Receiver-side dynamic binding.** An unmarked declaration uses its ordinary own or lexical context. Only a receiving `dynamic` declaration enables same-named caller fields to take precedence over lexical sources; reading and autofill need no modifier on the caller field. A dynamic write to the selected caller place additionally requires that source field to be declared `dynamic` and must satisfy the ordinary write, admission, const/immutable and lifetime rules for that selected place. This permission neither changes an own place into an alias nor adds copy-back; explicit paths/references retain ordinary access rules. `dynamic: int: x` declares a typed input or local, and `dynamic: x` is a full declaration with a computed type. There is no separate unmarked declaration form with a computed type. In a callable's DATA either form contributes an ordinary formal argument; in CODE it creates an own local place. An own place receives an explicit actual, its ready/default description, or permitted autofill without becoming an alias. An external reference to a dynamic declaration in a lexical ancestor retains the ordinary caller-place and transitive-fallback rules. Ready own defaults are retained unless explicitly replaced. These examples pass ordinary helper inputs and mutable state explicitly; Visitor deliberately demonstrates receiving contextual declarations. [The common binding rule](../LMX_semantics.en.md#dynamic-lexical-overlay)

**DATA frames and CODE locals.** A method is a CODE Structure contained in DATA; there are no lexical function declarations inside executing CODE. A call reuses the already active frame of its exact DATA owner, including a sibling method with the same DATA and recursion; it creates a new DATA frame when none is active. CODE locals, control and result belong to the individual call. Every entry performs the full argument, binding and admission mechanism: an explicit actual updates the shared place, while omission keeps its ready retained value without restarting a default. Writes are visible directly, without restoration or copy-back on return. Active DATA frames remain available through arbitrary lexical depth; traversing inactive intermediate DATA does not activate it. Non-dynamic CODE locals are not captured, and a returned CODE reference alone does not preserve an exited frame. [Retained DATA frames](../LMX_semantics.en.md#retained-data-frame)

`node\` selects lexical stored data; it is not a parent operator. Explicit paths are used for state that must survive separate calls. `copy` and `merge` copy source graph material under their respective contracts. A local working value and stored graph data are distinct. Product and snapshot examples write their intended values into the graph before copying it.

A physical blank line closes the entire root syntax block. An inner `---` may mark an explicit boundary while the enclosing structure continues. An ordinary decrease to an established indentation level needs no closing word or fence, including a decrease through several levels. `return` acts at its written DATA or CODE position and is never a trailer. EOF can close the final block.

[Binding rules](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

A binary operator binds one left and one right occurrence. In `(a b) op (c d)`, each side remains a separate group that the method consumes according to its contract. An array `S` retains its boundary inside an expression: `1 + 2 + S + 4` groups as `1 + 2 + (contents of S) + 4`. With `S1: 3` and `S2: 5`, `1 + 2 + S1 S2 + 4` contains two Expressions and produces the LMX group `(6 9)`. Every group is itself LMX: both a structure and an array. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. Grouping does not execute undemanded arguments or replay effects; the consumer determines whether to read a value, a place or an unevaluated form. The target method's DATA is established before argument binding. [Common algorithm](../EXPRESSION_GROUPING.md).

## Comparison table

[Excel with formulas](LMX_Comparison_10-18.xlsx) · [PDF](LMX_Comparison_10-18.pdf)

The main metric counts non-whitespace characters in each complete displayed program, including declarations, imports, necessary wrappers and demo. External invocation, main, printing, test harnesses and runtime code are excluded. Identifiers are not normalized; Python omits optional type annotations. Ratios are calculated from language totals, not averaged across patterns.

| Pattern | LMX | Python | Java | C++ | C# | TypeScript | Go | Rust |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| State | 273 | 250 | 326 | 307 | 267 | 283 | 325 | 340 |
| Chain of Responsibility | 309 | 297 | 549 | 361 | 461 | 437 | 441 | 434 |
| Composite | 301 | 295 | 480 | 453 | 469 | 499 | 312 | 379 |
| Proxy | 198 | 181 | 346 | 209 | 274 | 256 | 217 | 220 |
| Facade | 205 | 204 | 274 | 236 | 286 | 316 | 244 | 235 |
| Builder | 360 | 499 | 574 | 436 | 581 | 514 | 543 | 565 |
| Prototype | 181 | 209 | 280 | 165 | 273 | 219 | 199 | 225 |
| Memento | 343 | 396 | 460 | 381 | 450 | 440 | 450 | 456 |
| Bridge | 315 | 320 | 645 | 399 | 487 | 490 | 413 | 425 |
| **Total** | **2485** | **2651** | **3934** | **2947** | **3548** | **3454** | **3144** | **3279** |
| **Total / LMX** | 1.000× | 1.067× | 1.583× | 1.186× | 1.428× | 1.390× | 1.265× | 1.320× |

## 10. State

In State, the current state determines the next action of an object.

`current` holds a method reference. `closed` returns 0 and selects `opened`. In turn, `opened` returns 1 and selects `closed`. Three calls produce 0, 1 and 0. The example returns their sum.

[Compare eight solutions](10_state_comparison.en.md)

The current state chooses the behavior of the next call.

```lmx
MachineState:
    @: current @machine\closed

machine:
    @: state
    return: int
    closed:
        state\current := @opened
        return: 0
    opened:
        state\current := @closed
        return: 1
    demo:
        @: state (@: current @machine\closed)
        int: result state\current(state)
        result += state\current(state)
        result += state\current(state)
        return: result
```
**Invocation:** `machine\demo()`. **Expected result: 1.**

demo starts with MachineState.current = closed. The first call returns 0 and selects opened, the second returns 1 and selects closed, and the third returns 0. Three statements make effect order explicit. Their sum is 1.

States are callable behaviors; a separate State class hierarchy is not required. Every demonstration creates a fresh MachineState and passes it explicitly to the selected behavior. Each method replaces state\current, which selects the next behavior.

**LMX: 273** non-whitespace characters. [Eight-language comparison](10_state_comparison.md).

[Refactoring.Guru — State in Python, conceptual example](https://refactoring.guru/design-patterns/state/python/example)

## 11. Chain of Responsibility

Chain of Responsibility passes a request along a sequence of handlers until one accepts it.

`negative` returns 1 for a negative number and `even` returns 2 for an even one. Zero passes the request on. The inputs −2, 4 and 3 yield 1, 2 and 0. With `even` first, −2 yields 2.

[Compare eight solutions](11_chain_of_responsibility_comparison.en.md)

Two replaceable handlers: the second receives a request only if the first declines.

```lmx
chain:
    int: value
    @: first @negative
    @: second @even
    return: int
    negative:
        if: value < 0
            return: 1
        return: 0
    even:
        if: value % 2 = 0
            return: 2
        return: 0
    dispatch:
        int: result first(value)
        if: result
            return: result
        return: second(value)
    demo:
        int: result dispatch(-2)
        result += dispatch(4)
        result += dispatch(3)
        result += dispatch(-2, @even, @negative)
        return: result
```
**Invocation:** `chain\demo()`. **Expected result: 5.**

With the default order, requests -2, 4, 3 yield 1, 2, 0. An explicit reverse order yields 2 for the same -2. Their sum is 5. Once the first handler accepts a request, the second is not invoked.

A minimal chain of exactly two configurable handlers. The first accepting handler ends processing; if both decline, the result is 0. Arbitrary chain length, an empty chain and asynchronous handlers are outside this scenario.

**LMX: 309** non-whitespace characters. [Eight-language comparison](11_chain_of_responsibility_comparison.md).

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
    @: left
    @: right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @: a derive(@Leaf, (int: value 2))
        @: b derive(@Leaf, (int: value 3))
        @: c derive(@Leaf, (int: value 5))
        @: inner derive(@Pair, (@: left b; @: right c))
        @: tree derive(@Pair, (@: left a; @: right inner))
        return: tree\total()
```
Each derive applies the same structural construction as the former collected merge: it takes the model and overlay, producing one object for the corresponding reference variable. The core implementation is disclosed alongside the receiver sources; all original fields and construction values remain present.

**Invocation:** `Pair\demo()`. **Expected result: 10.**

Leaves a=2, b=3, c=5 are created; inner pairs b with c, and tree pairs a with inner. inner.total yields 8 and tree.total yields 10. The same operation works for further nesting of Pair.

A finite acyclic binary tree: every internal node has exactly two children and depth is arbitrary. LMX merge copies the used graph and redirects references, rather than sharing mutable a/b/c objects. Other versions use references or borrows. The comparison covers construction and reading without later leaf changes; copying costs and tree-editing semantics are not equated.

**LMX: 301** non-whitespace characters. [Eight-language comparison](12_composite_comparison.md).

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
    @: left
    @: right
    return: int
    total:
        return: left\total() + right\total()
    demo:
        @: a (merge(@Leaf, (int: value 2)))
        @: b (merge(@Leaf, (int: value 3)))
        @: c (merge(@Leaf, (int: value 5)))
        @: inner (merge(@Pair, (@: left b; @: right c)))
        @: tree (merge(@Pair, (@: left a; @: right inner)))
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
        return: real(value)
    demo:
        @: request @proxy
        int: denied request(-3)
        int: allowed request(7)
        request := @real
        return: denied + allowed + request(-3)
```
**Invocation:** `requests\demo()`. **Expected result: 8.**

Through proxy, request(-3) returns 0 without calling real. request(7) delegates and returns 14. After request is replaced by real, the same negative request returns −6. The demo totals 0 + 14 − 6 = 8.

This is a minimal protection proxy with a fixed service and a numeric admission rule. It preserves rejection and delegation; authentication, caching and a general proxy constructor are outside the scenario. The example defines the policy, not the language.

**LMX: 198** non-whitespace characters. [Eight-language comparison](13_proxy_comparison.md).

[Refactoring.Guru — Proxy in Python, conceptual example](https://refactoring.guru/design-patterns/proxy/python/example)

## 14. Facade

A facade brings several operations together behind a single call.

`quote` calculates the cost of an order. Three items at 10 cost 30. Shipping depends on weight and zone and costs 2 × 2 + 1 × 5 = 9. The named arguments `weight` and `zone` pass these inputs to `fee`.

[Compare eight solutions](14_facade_comparison.en.md)

An order quote combines product pricing and shipping; the client calls one quote operation.

```lmx
checkout:
    int: quantity
    int: price
    int: weight
    int: zone
    return: int
    subtotal:
        return: quantity * price
    fee:
        return: weight * 2 + zone * 5
    quote:
        return: subtotal(quantity price) + fee(weight := weight, zone := zone)
    demo:
        return: quote(3 10 2 1)
```
**Invocation:** `checkout\demo()`. **Expected result: 39.**

quote(3 10 2 1) obtains subtotal = 30 and fee = 9, then returns 39. The additional case quote(1 8 3 2) returns 24.

The facade coordinates two independently callable operations for product pricing and shipping. They need no separate namespace or class to remain separate operations: as in Python, they share one group. Payment, inventory transactions and rounding rules are outside the task.

**LMX: 205** non-whitespace characters. [Eight-language comparison](14_facade_comparison.md).

[Refactoring.Guru — Facade in Python, conceptual example](https://refactoring.guru/design-patterns/facade/python/example)

## 15. Builder

Builder lets a caller specify the properties of an object in stages.

Set the width to 3 and height to 4. `finish` produces a rectangle of area 12. Use the same builder to create a second rectangle with sides 5 and 2. Its area is 10.

[Compare eight solutions](15_builder_comparison.en.md)

Stepwise rectangle construction that returns an independent finished product.

```lmx
Rectangle:
    int: width 0
    int: height 0
    return: int
    area:
        return: width * height
    builder:
        int: value
        return: Rectangle
        set_width:
            node\width := value
        set_height:
            node\height := value
        finish:
            return: (merge(@Rectangle, ()))
    ---
    demo:
        builder\set_width(3)
        builder\set_height(4)
        @: first builder\finish()
        builder\set_width(5)
        builder\set_height(2)
        @: second builder\finish()
        return: first\area() + second\area()
```
**Invocation:** `Rectangle\demo()`. **Expected result: 22.**

After the first two steps, first has dimensions 3 and 4. Updating the workpiece to 5 and 2 does not change first: finish creates a separate graph. The areas are 12 and 10. Every demo sets both dimensions before its first finish, so repeated runs also return 22.

One product type, two steps, builder reuse and independent results. A separate Director and multiple product representations are outside the example. Dimensions are ordinary integers; geometric validation is not added in any language.

**LMX: 360** non-whitespace characters. [Eight-language comparison](15_builder_comparison.md).

[Refactoring.Guru — Builder](https://refactoring.guru/design-patterns/builder) · [Refactoring.Guru — Builder in Python](https://refactoring.guru/design-patterns/builder/python/example)

## 16. Prototype

A prototype provides the starting values for a new object.

`score` computes `10 * x + y`. First `bindFields` binds it to the point (7, 4). Using that point as a prototype, we change only `y` to 9. The scores are 74 and 79.

[Compare eight solutions](16_prototype_comparison.en.md)

Copy an already configured instance, preserving its behavior and independent fields.

<!-- counted-lmx: primary -->
```lmx
Point:
    int: x 3
    int: y 4
    return: int
    score:
        return: x * 10 + y
    demo:
        throws: ReceiverParent
        @: original bindFields(@Point\score, (int: x 7))
        @: replica bindFields(original, (int: y 9))
        return: original() + replica()
```
**Invocation:** `Point\demo()`. **Expected result: 153.**

The DATA of original contains (7,4), while replica owns (7,9). The references now denote the copied score methods; their actual owners are parent(original) and parent(replica). bindFields clones the real DATA and overlays defaults while retaining its method, so the second copy still comes from the configured first instance. Intermediate states before the old explicit x/y writes were not observed. No closure over a completed activation is introduced.

One concrete type with two scalar fields is cloned. The example does not compare deep copying of nested mutable objects, external resources or arbitrary subtype hierarchies. copy has a broader graph contract; this comparison exercises only the scenario shared by all programs.

**LMX: 181** non-whitespace characters. [Eight-language comparison](16_prototype_comparison.md).

[Refactoring.Guru — Prototype](https://refactoring.guru/design-patterns/prototype) · [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)

### Previous procedural LMX — excluded from character counts

<!-- uncounted-lmx: procedural -->
```lmx
Point:
    int: x 3
    int: y 4
    return: int
    score:
        return: x * 10 + y
    demo:
        @: original (merge(@Point, ()))
        original := parent(original\score)
        original\x := 7
        @: replica (merge(original, ()))
        replica := parent(replica\score)
        replica\y := 9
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
    int: value
    int: state 0
    return: int
    set:
        node\state := value
    read:
        return: node\state
    history:
        @: snapshot
        return: Editor
        save:
            return: (merge(@Editor, ()))
        restore:
            node\state := snapshot\state
    ---
    demo:
        set(5)
        @: first history\save()
        set(9)
        @: second history\save()
        set(13)
        history\restore(snapshot := first)
        int: low read()
        history\restore(snapshot := second)
        return: low * 10 + read()
```
**Invocation:** `Editor\demo()`. **Expected result: 59.**

The first save captures 5 and the second captures 9. set(13) changes only the current Editor. restore(first) restores 5, retained in low; restore(second) restores 9. The result is 5×10+9. The caretaker uses only save, restore and the current object’s ordinary read operation.

This is a minimal Memento with a cooperative API contract: the caretaker neither reads nor changes snapshot internals. Protection against deliberate access, snapshot immutability, owner validation and history limits are not claimed for any version. State consists of one number; no external resources are copied.

**LMX: 343** non-whitespace characters. [Eight-language comparison](17_memento_comparison.md).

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
        level += 1
        return: output(level)
    demo:
        @: control @basic
        @: output @radio
        int: total control(4 output)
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

**LMX: 315** non-whitespace characters. [Eight-language comparison](18_bridge_comparison.md).

[Refactoring.Guru — Bridge in Python, conceptual example](https://refactoring.guru/design-patterns/bridge/python/example)
